## 2.3.3 (2026-12-29)

### Fix

- **report**: support an AOI without mountain belts in sub B
- **notebooks**: read sub A results by their string year key

## 2.3.2 (2026-12-22)

### Fix

- **report**: count a belt or class missing on one side as zero area

## 2.3.1 (2026-12-08)

### Fix

- move to pysepal 4.4.1

## 2.3.0 (2026-11-19)

### Feat

- move to the native Solara MapApp

### Fix

- drop the chart resize nudge, require ipecharts 1.4.2
- use solara.Markdown for the land-cover description

## 2.2.1 (2026-11-16)

### Fix

- move to pysepal 4.2
- open the published documentation from the Documentation link

## 2.2.0 (2026-11-06)

### Feat

- show, hide and export the bioclimatic belts from the layers table

## 2.1.0 (2026-11-05)

### Feat

- add Spanish and French translations
- show and export layers from a table

### Fix

- show the Get classes button when the user reclassifies a map

## 2.0.0 (2026-11-05)

### Feat

- replace the widget app with a Solara app built on pysepal

### Fix

- keep the years and classes when a questionnaire answer keeps the dataset
- let Close discard the edits of the years and land cover dialogs

### Refactor

- use one message catalogue
- remove unused code

## 1.3.1 (2026-10-27)

### Fix

- use each sub-indicator's own remap matrix in the calculation
- set the default reporting years when the land cover images load before Indicator settings

## 1.3.0 (2026-10-26)

### Feat

- add selectable Sub-indicator A and B dashboards with mountain-belt and period controls
- show land-cover transitions as a Sankey chart or impact-colored matrix
- include bioclimatic belt codes in exported raster layers and document their meaning

### Fix

- reuse calculated dashboard results until inputs change
- improve dashboard sizing, chart loading, and AOI selection behavior

### Build

- require pysepal 4.1.0 or newer within the 4.x series

## 1.2.4 (2026-09-23)

### Fix

- restore RSA latitude correction
- make the real surface area image scale-invariant
- read DEM neighbours before clipping to the AOI
- use the DEM cell's true E-W and N-S sizes in the real surface area

### Refactor

- drop dead nominalScale max

## 1.2.3 (2026-09-22)

### Fix

- use the pysepal 4.0 file, client and message APIs

## 1.2.2 (2026-09-03)

### Fix

- pin anyio below 4.15

## 1.2.1 (2026-09-02)

### Fix

- require pysepal 3.8.3
- **map**: use the SEPAL_* basemaps so the CARTO key fallback applies
- cap pysepal below 4 and require 3.8.2

## 1.2.0 (2026-07-30)

### Feat

- unified map legend for thematic layers (#81)

### Fix

- **export**: pass recipe folder as str to pysepal create_folder

## 1.1.0 (2026-07-30)

### Feat

- **reclassify**: clip+bbox for custom-LC class extraction and remap
- **gee**: clip+bbox for layer display, export, and frequency histogram
- **gee**: clip+bbox reductions to support large/dense AOIs (drop simplified L0)
- migrate from sepal_ui@solara3 to pysepal 3.7

### Fix

- overwrite=True on remote file writes (pysepal-api 409s on existing)
- **ci**: stop installing the deleted test_requirements.txt (#86)

### Perf

- **report**: read transition matrix once instead of per row

## 1.0.1 (2026-07-20)

### Fix

- **aoi**: drop local vector file method from the AOI selector (#85)

### Perf

- **memory**: run under jemalloc to bound RSS (#82)

## 1.0.0 (2026-05-27)

### Feat

- refactor notebooks for script calculation
- trigger rebuild
- trigger rebuild
- **sub_b_report**: revert filtering of reporting years for sub ind b.
- **adminView**: use FAO gaul 2024.
- typo
- optional reclassify custom map
- allow individual exportation (#75)
- send to brackground when "User limit exceed" (#74)

### Fix

- replace removed pkg_resources with importlib.resources and pin pygaul<0.4 (#80)
- use sepal user-files module to download files
- super close dialog
- use parent method to open dialog
- pin uvicorn version. see: https://github.com/widgetti/solara/issues/110
- set main process
- use camel_case for max pixels param, as it is required by geeinterface
- fix questionnaire logic - when user selects custom lulc, and no need to reclassify, we just reset and pass an empty reclassify table
- fix methods to read remote and local files - some files need to be dinamically read from local and others from remote
- **GaulDataset**: use correct dataset
- reset default matrix when dont need to reclassify
- convert string years to int when reading from task

### Refactor

- ingore result files
- use solara setup from sepal_ui
- use solara setup from sepal_ui

## 0.8.1 (2024-10-31)

### Fix

- fix sub_b reporting table (#72)

## 0.8.0 (2024-10-20)

### Feat

- reorder drawers

### Fix

- remove proje4ct from imports, update repo if it is already cloned (#68)
- remove proje4ct from imports, update repo if it is already cloned (#68)
- selfmask from remapped images. closes #61

### Refactor

- remove legacy graphs
- remove legacy graphs
- allow 0 as missing values
- update on change
- move imports
- use ipecharts and replace old sankey

## 0.7.0 (2024-08-23)

### Feat

- reorder drawers
- rebuild environment. init gee with sepal_ui. Add ui tests and workflows
- nox s
- use threadpoolexecutor again, after solving the issue related with multiple initializations of ee.initialize
- cast strings to integers
- reduceRegions to reduce_region_dict

### Refactor

- remove legacy unit test
- remove legacy initialize
- debug reduce region to regions
- hard-copy  Translator class instead of importing from sepal_ui
- initialize gee in ui
- get rid off sepal_ui in scripts

## 0.6.0 (2024-04-25)

### Feat

- function simplification
- workflow to calculate subindicator B
- allow max 10k as output scale
- add activation switch to scale slider and wrap additional option on a expansion panel
- use coarser scale if land cover map is too fine when querying the classes of the image
- add scale optional parameter to the UI

### Fix

- fix export reports function
- add alert dialog on dashboard map
- resize dashboard map after changing tabs.

### Refactor

- reposition the tooltip of the scale slider
- **download_task**: store app state on json file to download tables - Change the location of the download tile as a new independend tile - Save app state in a json file containing also the task id
- rename sub a manual calculation notebook

## 0.5.0 (2024-03-04)

### Feat

- improve in app ifno
- define step by step process to calculate and report sub_a indicator
- add meaningfull error when there's no the home folder
- add meaningfull error when there's no the home folder
- Add authentication cell

### Fix

- fix gee timeout error
- fix gdrive download

### Refactor

- download & export tables when task used
- drop concurrent operations
- remove auth

## 0.4.0 (2023-12-17)

### Feat

- remove maps when values have changed
- improve time out computation
- improve error handling
- **tables**: rename and standarize transition table headers. - improve error handling
- **local_matrix**: copy transition matrix on local side

### Fix

- **legend**: set mountain legend on aoi map

### Refactor

- remove legacy code
- **biobelt**: increase max piexels

## 0.3.0 (2023-12-11)

### Feat

- use sepal_ui==2.17 to avoid conflicts with ipyleaflet
- rename results drawer
- align layer handler components
- add export as GDrive

### Fix

- fix layer handler broken event

### Refactor

- change TBD wording
- change degradation color palette
- **about**: add module documentation
- use sepal venv
- set sepal entry point
- **map_dashboard**: add B land cover layers
- enlarge dialog width
- **dash_map**: display readable layer names
- debug
- use custom legend
- typo

## 0.2.0 (2023-12-04)

### Feat

- add export dialog to export images
- set default height to aoi map
- give an unique name to the session
- add results map dashboard
- update about info
- add chips for sub_b
- update dashboard values
- set venv

### Refactor

- rename app
- **decorator**: drop debug param
- set sepal venv

## 0.1.0 (2023-11-27)

### Feat

- **tabs**: Add dark theme support to Tabs widget
- merge all tables into one export, apply styles to output
- set max-min-width
- set default data on sub_indicator_b inputs
- **alert**: fix multialert individual states
- **model.py**: define a default dem value to calculate rsa
- use set degradation values from 1 to 3
- function to plot degradation transition
- define transition degradation table
- modularize computation as independent script module
- refactor subindicator b years collection
- define test suite for reduced regions
- udpate uis
- versioning
- update deprecated pandas mehtod
- decorate settings buton on event. Add missin translation keys
- show default matrix for subindicator A as a dialog
- improve ui experience
- use BaseDialog on reclassify dialogs and validate file input on reclassify tile
- set alert as dialog
- add noxfile
- simplify aoi definitio
- use latest stable commit from sepal_ui
- create and use about tile as entry point to the app
- export results
- use virtual env
- allow and force headers for lc_classification file
- split dashboard for different indicators
- raise exception when there's no an aoi selected?
- add validation methods
- only calculate selected indicators
- remove unused files
- minor changes
- link transition matrix table with model. widget improvement
- define minimum requirements for custom transition matrix
- add second select widget to select belts in sub_b
- define custom inputs for sub_indicator b
- define workflow to export mountain area report
- add get_sub_b_years_labels fucntion
- **refactor**: add subindicator B dashboard:
- fully isolate CustomListB.
- adapt to latest scheme for table2 and table 3
- sankey plot
- sankey plot
- differenciate between sub a and b after computation
- differenciate between sub a and sub CustomLists
- set interpolation method for sub_indicator a
- get interpolation breaks
- tune of scripts to get years to calculate
- create alert for calculation contents
- use same year selecto for subB
- get dashboard tile independently
- name tile for easier access
- perform calculation with different indicators
- link reclassification asset with model
- link reclassify tables with model
- allow use custom target land cover classes
- separate Target Classes Dialog
- add typings to gitignore
- sepal_ui==2.16.0
- fix clear year inputs
- move to sepal_ui==2.15.2
- expansion panel
- adapt subindicator cards to match year of interest
- update to sepal_ui>2.15
- add components
- update no_ui
- add some keys
- add land cover transition matrix to the UI with questionarire
- set UI and concurrent workflow to faster calculation of subindicators
- UI for land cover transition impacts between years
- define calculation UI allowing select suba and subb
- create task msk icon widget to mutate within an alert
- set sub indicator a and b workflow
- functions to parse raw result and export results
- set new parameters
- new component keys
- add matrix and lulc_classes traits
- clean up
- new keys
- link selectable chips with dashboard display cards:
- add ic_items trait. It will be listened to populate selection cards
- link selection cards with model and dashboard cards
- embed indicator's into dialogs. Refactor dashboard
- set calculation tile
- set widgets to allow multiple calculatio dates
- create customizable legend control to display multiple variables
- get zonal statistics for bioclimatic belts and return json file
- refactor aoi view and tile to display bioclimatic belts
- add legend component
- scripts to retrieve and calculate new sdg 15.4.2 proposal
- reset the model if the mgci computation couldn't be completed
- run calculation in GEE background when is timed out. See: #30, #31
- change results dir, and closes #32
- make realsurfacearea off as default
- **reports**: closes #23 and therefore close #16
- force the use of an aoi
- remove process scale widget and calculate it based on the coarse input resolution, fix partially #16
- create a switch widget in dashboard to not/use the real sruface area
- only display the reclassified image within the kapos layer
- only display the reclassified image within the kapos layer
- create the display units as parameter, could be useful in some points #8.
- create the display units as parameter, could be useful in some points #8.
- create a custom questionaire. closes #18
- perfrom real surface area. closes #20
- define default map matrix and land use class asset id by default
- create description based on #15 and #10
- create a bool questionaire widget
- include 7th kapos class in the surrounding classes
- add gee workflow to calculate  7th kapos class
- add custom names to the aoi selector tile, fix partially #7 item 4
- include m49 code in the outputs, fix #13
- fix #12
- create a distitive output folder and fix minor typos
- create button to download outputs
- Workflow to create the summary output
- totally fix #4
- provide a default ipcc classification system
- create ipcc file for using defaults classification

### Fix

- add variable to all
- change default esa cci dataset, add custom dem to model
- use the geoareaname instead of code
- display only fao gaul contries that matches with m49. closes #7
- remove class 7 until we find a workaround
- use the finer scale. related to #30
- fix env in notebook
- debug
- typo
- change text, as requested by #16
- typos
- add imports
- add new constant to the all variable
- image borders
- typos
- fix mgci calculation
- typo

### Refactor

- clear
- calc drawer icon
- validation on selected sub_b
- **export**: sort tables
- **validation**: modularize validation step
- **reporting**: move export to calculation
- move message to end
- add vegetation tile
- remove legacy drawer
- update
- **sub_b**: improve subindicator b dashboard and report calculations
- create transition field on transition matrix
- outdated file
- rename gee calculations
- rename gee module
- **sub_b_calculation**: redone sub indicator B calculation
- **scripts**: reduce regions  modularizaion
- fix deprecation warnings from sepal_ui
- remove legacy button definition
- use base dialog
- fix typo
- display vegetation process as dialog
- typing
- move questionnaire from custom widgets and remove reclassify question
- clean leftover
- minor updates
- set schema for reporting tables
- change location of actions
- modify export report description text
- set scheme for sub indicator B
- clean leftoeveR:
- remove unused function and set typing definitions to functions
- remove and import functions from report_scripts
- move and merge getters that are used in reports scripts
- modify columns used for sub_a indicator and add cols for mountain area table
- use consistent header labels
- change workflow for breakpoints sub A
- simplify v_model from custom_list
- add vscode to gitignore
- minor clean up
- add expansion panels divided by subindicators
- remove unused params
- fallback to sepalui 2.14.2
- minor changes
- minor adaptation
- modify model workflow to adapt new indicator
- untrack new_indicator old files
- clean up imports, remove legacy code, minor changes
- return also feature collection id imgs and avoid multiple calls
- adapt vegetation tile with refactored reclassify widget
- link new reclassify component with indicator widgets
- change the way as the land cover classes are retrieved. now we're able to get from Image Collection instead of single images
- simplift reclassification tyle, doing specific calls to custom reclassification view
- remove legacy ui
- simplify reclassification widget, improvementes in UI/UX
- include  new parameters
- reclassify widget, making it simplier and improved UI/UX
- define transition and translation matrixes
- change translator message structure
- remove units, we"re always using sqkm, not anything else
- use else instead of rewrite
- **statistics-report**: refactor and re-allocate elements from the dasboard:
- **statistics-report**: refactor and re-allocate elements from the dasboard:
- adapt to the new reclassify model
- kapos class and real surface area
- kapos class and real surface area
- Create a new vegetation tile with a custom reclassify tile to fill the requeriments to close #15
- fix #18
- adapt ui to new components
- reallocate folders
- prevent loading multiple dashboards and rebuild tooltips due to the well known ipyvuetify bug, doc:add useful process messages.
- remove deprecated constants
- link useful reclassify model attributes with mgci_model (band as year, and the destination classes). Fix other elements.
- adapted to the new reclassification tile. The visualization are now done in the reclassification process.
- refactor elements by cleaning imports
