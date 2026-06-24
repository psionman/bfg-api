# History

## 1.3.3 - xx June 2026
1. Remove _version.py and and fall back on package version (pyprojoect.tom)
2. Ensure bfg.log is created when new version deployed
3. Tidy up imports in tests


## 1.3.2 - 22 June 2026
1. Refactor logging to use structlog
2. Refactor settings.py to use crf, cors, environs and definitions

## 1.3.1 - 3 March 2026
1. Remove bfg subdomain

## 1.3.0 - 28 January 2026
Use with netlify Version 3.2.0
1. Major changes in urls and views using POST
2. Refactor all modules
3. Alter settings.py to utilise csrf


## 1.2.4 - 2 January 2026

1. Rationalise logger objects
2. Add User to models

## 1.2.3 30 Dec 2025

1. Add trick_cards to board_context

## 1.2.2 29 Dec 2025

1. Log messages sent and received


## 1.2.1 28 Nov 2025

1. SHow pbn on board selection logging

## 1.2.0 19 Nov 2025

1. Standardise logging messages
2. Fix undo bidding

## 1.1.0 14 Oct 2025

1. Change logger to structlog
2. Add new logging items, seat, login/out, bidding

## 1.0.6 20 June 2024

1. Various cosmetic changes

## 1.0.5 3 Nov 2023

1. Fix get archive board

## 1.0.4 17 Aug 2023

1. Fix undo in Solo

## 1.0.3 17 Aug 2023

1. Fix score adjustment in undo

## 1.0.2 24 July 2023

1. Include bdg_rest in versions
2. Retain trick_leader if  last trick is empty

## 1.0.1 21 July 2023

1. Major rewrite of undos

## 1.0.0 12 July 2023

1. Start of version recording.
2. Undos working bfg netlify version 0.1.6
