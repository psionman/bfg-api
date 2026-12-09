# History

## Version 1.5.6 - 9 December 2026
1. Update logging configuration

## Version 1.5.5 - 6 December 2026
1. Change modes and allow bid comment selection
2. General tidy up

## Version 1.5.4 - 28 July 2026
1. Add version endpoint

## Version 1.5.3 - 28 July 2026
1. Add gunicorn to dependencies
2. Get version from pyproject.toml
3. Add deploy command to justfile

## Version 1.5.2 - 27 July 2026
1. Fix card play when completinmg hand if trick was complete
2. Add claim_accepted parameter to get_unplayed_cards_for_board_hands

## Version 1.5.1 - 27 July 2026
1. Fix unplayed cards not being generated for dislay score

## Version 1.5.0 - 26 July 2026
1. Move from sqlite to postgres

## Version 1.4.0 - 26 July 2026
1. Add database locking on Room

## Version 1.3.5 - 13 July 2026
1. Fix appplication room.board to room.board_mumner

## Version 1.3.4 - 13 July 2026
1. Fix bug in room board

## Version 1.3.3 - 9 July 2026
1. Remove _version.py and and fall back on package version (pyproject.toml)
2. Ensure bfg.log is created when new version deployed
3. Tidy up imports in tests


## Version 1.3.2 - 22 June 2026
1. Refactor logging to use structlog
2. Refactor settings.py to use crf, cors, environs and definitions

## Version 1.3.1 - 3 March 2026
1. Remove bfg subdomain

## Version 1.3.0 - 28 January 2026
Use with netlify Version 3.2.0
1. Major changes in urls and views using POST
2. Refactor all modules
3. Alter settings.py to utilise csrf


## Version 1.2.4 - 2 January 2026

1. Rationalise logger objects
2. Add User to models

## Version 1.2.3 30 Dec 2025

1. Add trick_cards to board_context

## Version 1.2.2 29 Dec 2025

1. Log messages sent and received


## Version 1.2.1 28 Nov 2025

1. SHow pbn on board selection logging

## Version 1.2.0 19 Nov 2025

1. Standardise logging messages
2. Fix undo bidding

## Version 1.1.0 14 Oct 2025

1. Change logger to structlog
2. Add new logging items, seat, login/out, bidding

## Version 1.0.6 20 June 2024

1. Various cosmetic changes

## Version 1.0.5 3 Nov 2023

1. Fix get archive board

## Version 1.0.4 17 Aug 2023

1. Fix undo in Solo

## Version 1.0.3 17 Aug 2023

1. Fix score adjustment in undo

## Version 1.0.2 24 July 2023

1. Include bdg_rest in versions
2. Retain trick_leader if  last trick is empty

## Version 1.0.1 21 July 2023

1. Major rewrite of undos

## Version 1.0.0 12 July 2023

1. Start of version recording.
2. Undos working bfg netlify version 0.1.6
