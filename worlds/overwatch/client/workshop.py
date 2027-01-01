from .context import OverwatchContext
from itertools import groupby
from .. import heroes, maps

def get_file(ctx: OverwatchContext):
    received = [item.item for item in ctx.items_received]

    if len(received) == 0:
        return "No data detected, connect to your archipelago room first"

    modes_settings = []
    sorted_maps = sorted([maps[x] for x in received if x in maps], key=lambda x: x.category) # Already sorted in JSON but just to be safe
    for key, group in groupby(sorted_maps, lambda x: x.category):
            modes_settings.append("""
    %MODE%
    {
        enabled maps
        {
            %MAPS%
        }
    }
""".replace("%MODE%", key).replace("%MAPS%", "\n".join(x.name for x in group)))

    return """
settings
{
	modes
	{
		%MAPS%
	}
}

rule ("Lock player class") {
    event {
        Ongoing - Each Player;
        All;
        All;
    }
    conditions {
        Event Player == Host Player;
    }
    actions {
        Set Player Allowed Heroes(Event Player, Array(%HEROES%));
    }
}

rule ("Log round start") {
    event {
        Ongoing - Global;
    }
    conditions {
        Is Game In Progress == True;
    }
    actions {
        Log To Inspector(Custom String("ROUND_START,{0}", If-Then-Else(Is Team On Defense(Team Of(Host Player)), Custom String("DEFEND"), Custom String("ATTACK"))));
    }
}

rule ("Log keep alive") {
    event {
        Ongoing - Global;
    }
    conditions {
        Is Game In Progress == True;
    }
    actions {
        Wait(10, Abort When False);
        Log To Inspector(Custom String("TICK"));
        Loop If Condition Is True;
    }
}

rule ("Log elimination and assists") {
    event {
        Player Earned Elimination;
        All;
        All;
    }
    conditions {
        Event Player == Host Player;
    }
    actions {
        Log To Inspector(Custom String("ELIMINATION,{0}", Hero Of(Host Player) ));
    }
}

rule ("Log checkpoint 1") {
    event {
        Ongoing - Global;
    }
    conditions {
        Is Objective Complete(0) == True;
    }
    actions {
        Log To Inspector(Custom String("OBJECTIVE_1,{0},{1}", Hero Of(Host Player), If-Then-Else(Is Team On Defense(Team Of(Host Player)), Custom String("DEFEND"), Custom String("ATTACK")) ));
    }
}

rule ("Log checkpoint 2") {
    event {
        Ongoing - Global;
    }
    conditions {
        Is Objective Complete(1) == True;
    }
    actions {
        Log To Inspector(Custom String("OBJECTIVE_2,{0},{1}", Hero Of(Host Player), If-Then-Else(Is Team On Defense(Team Of(Host Player)), Custom String("DEFEND"), Custom String("ATTACK")) ));
    }
}

rule ("Log payload delivered") {
    event {
        Ongoing - Global;
    }
    conditions {
        Is Objective Complete(2) == True;
    }
    actions {
        Log To Inspector(Custom String("OBJECTIVE_3,{0},{1}", Hero Of(Host Player), If-Then-Else(Is Team On Defense(Team Of(Host Player)), Custom String("DEFEND"), Custom String("ATTACK")) ));
    }
}

rule ("Log round end") {
    event {
        Ongoing - Global;
    }
    conditions {
        Is Between Rounds == True;
    }
    actions {
        Log To Inspector(Custom String("ROUND_END,{0},{1},{2}", Hero Of(Host Player), Team Score(Team Of(Host Player)), Current Map ));
    }
}

rule ("Log match end") {
    event {
        Ongoing - Global;
    }
    conditions {
        Is Match Complete == True;
    }
    actions {
        Log To Inspector(Custom String("MATCH_END_HERO,{0},{1},{2}", Hero Of(Host Player), Team Score(Team Of(Host Player)), Team Score(Opposite Team Of(Team Of(Host Player))) ));
        Log To Inspector(Custom String("MATCH_END_MAP,{0},{1},{2}", Current Map, Team Score(Team Of(Host Player)), Team Score(Opposite Team Of(Team Of(Host Player)))));
    }
}""".replace("%MAPS%", "\n".join(modes_settings)).replace("%HEROES%", ", ".join(f'Hero({heroes[x].name})' for x in received if x in heroes))