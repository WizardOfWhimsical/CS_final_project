# Python D&D Character Creator

**Complete project summary and development record**

> Project consolidation · December 7, 2026

This document consolidates the project-thread summaries into a project overview. It documents the project's purpose, development history, existing functionality, technical decisions, known issues, and future direction.

The emphasis is on major development actions and why they matter, rather than every individual coding change.

## Table of contents

0. [Using the character creation instructions](#0-using-the-character-creation-instructions)
1. [Project ideas](#1-project-ideas)
2. [Development progress](#2-development-progress)
3. [What works](#3-what-works)
4. [What does not work yet](#4-what-does-not-work-yet)
5. [Issues along the way](#5-issues-along-the-way)
6. [Future features](#6-future-features)
7. [API endpoints used](#7-api-endpoints-used)
8. [Overall project status](#8-overall-project-status)

## 0. Using the character creation instructions

Run the character creation instructions from the `Character_Creation` directory:

```bash
python3 character_instructions.py
```

The `create_character()` function in `character_instructions.py` creates a `Character` object from `CharacterCreation.py`, retrieves the character creation instructions from the Open5e API, and displays the steps.

At each step, enter `q` at the `quit?` prompt to save the current character data to `character_save.json` and exit. Otherwise, follow the prompts for the displayed step:

- Step 1 asks which class you would like to be.
- Step 2 asks for a background, species, and languages.
- Step 3 attempts to assign ability scores.

The ability-score step is currently incomplete and may raise an error.

## 1. Project ideas

### 1.1 Project purpose

The project is a Python-based Dungeons & Dragons character creation application built around the Open5e API V2.

The primary objective is to create a functional character creator that guides a player through building a D&D character while providing relevant descriptions, explanations, and mechanical information.

The application should do more than present a list of choices. When a player selects a species, class, background, or other character attribute, they should have access to enough information to understand that selection.

The intended result is a usable character sheet containing the information required to represent and manage a playable character.

The project is not intended to become an unnecessarily complicated D&D game engine. Its focus is character creation, character information, and the functionality needed to support a usable character sheet.

### 1.2 Primary application paths

The application is envisioned with two primary starting options:

#### Explore Open5e

An API exploration and navigation experience that allows users to inspect available resources, retrieve information, and learn about available D&D content.

#### Create a Character

A guided character creation experience that uses information retrieved from Open5e to populate a `Character` object.

These paths serve different purposes:

- Exploring the API is about discovering and understanding available information.
- Character creation uses that information to build a playable character.

### 1.3 Character architecture

The `Character` object is intended to be the central representation of the player's character.

It should hold information collected throughout character creation, including:

- Name and age
- Species
- Class
- Background
- Ability scores and modifiers
- Proficiencies
- Skills
- Abilities and traits
- Spells
- Equipment
- Experience points
- Hit points
- Spellcasting limitations

The architecture should allow individual attributes to be modified without recreating the entire character. Individual setter methods are being considered for this reason.

Another design consideration is preserving the origin of character modifications. For example, if an ability score receives bonuses from multiple sources, the character should retain information about those sources rather than storing only the final calculated number.

The proposed stat structure uses collections of objects to preserve bonus information and its source.

### 1.4 Character creation as a guided process

Character creation is intended to be divided into individual stages.

The discussions identified approximately seven instruction sets associated with the creation process. Each stage should:

1. Provide instructions.
2. Present relevant choices.
3. Collect the player's selections.
4. Contribute information to the `Character` object.

The initial instruction function discussed was `character_creation_instructions()`. Its intended responsibility is to introduce the process, retrieve or display introductory information, and transition the player into character creation.

Each stage should remain independent enough that it can be developed and maintained separately.

### 1.5 Character data and persistence

The character should retain its information as it progresses through creation.

A proposed approach is to save character information after each completed stage rather than waiting until character creation is finished. This would prevent previously completed information from being lost if a later stage fails.

JSON is the intended storage format.

### 1.6 API exploration and information retrieval

The Open5e API is the primary information source.

Rather than manually constructing large collections of D&D information, the application retrieves relevant information from the API.

Exploration revealed relationships between resources, particularly:

- Species and subspecies
- Species and traits
- Classes and class features
- Classes and proficiencies
- Background descriptions and characteristics

The application should account for these relationships rather than assuming every resource has an identical structure.

## 2. Development progress

This section documents work that has actually been attempted or completed, not proposed functionality.

### 2.1 Explored the Open5e API

Development has involved navigating the API, inspecting responses, following resource relationships, and identifying where relevant information is stored.

Resource categories explored include:

- Species
- Classes
- Backgrounds
- Spells
- Creatures
- Weapons
- Armor
- Languages
- Alignments
- Conditions
- Damage types
- Ability skills
- Rules
- Documents
- Item sets
- Game systems
- Publishers
- Licensing

This exploration established what information is available and how resources relate to character creation.

The API's search and filtering capabilities were also investigated to determine how specific records could be retrieved without processing entire collections. This investigation is ongoing.

### 2.2 Investigated species, subspecies, and traits

Species exploration revealed that character information can contain multiple levels of relationships.

For example, a species may have subspecies, and both may have descriptions and associated traits. Traits can contain mechanical information such as:

- Ability score increases
- Damage resistance
- Saving throw advantages

The Dragonborn example demonstrated that species can have substantially different trait collections.

The character creator cannot assume that every species has the same attributes or number of traits.

### 2.3 Developed class selection

Class selection was implemented and tested.

The implementation retrieves class information from Open5e and processes relevant information for the `Character` object.

Class proficiencies are organized by the level at which they become available. Each proficiency is standardized as a dictionary containing:

- `name`
- `description`
- `gained_at`

The `gained_at` field contains a levels list, creating a more consistent structure for storing and accessing proficiency information.

### 2.4 Developed background retrieval and filtering

Background selection progressed through API retrieval and filtering.

The regular V2 backgrounds endpoint returned HTML instead of the expected JSON response, so the beta V2 endpoint was used successfully.

The application can inspect background information and filter available backgrounds by user input. For example, entering `servant` successfully returns `court servant`.

Relevant inspected fields include:

- `name`
- `description`
- `type`
- `suggested_characteristics`
- `display_name`

The current assignment structure is being developed around retaining the name, description, and type.

### 2.5 Developed API navigation

API navigation functionality is implemented.

Working commands include:

- Back
- Forward
- Quit

Navigation behavior raised questions about preserving position and revisiting information without accidentally advancing the application. This led to the idea of introducing master commands recognized throughout the application.

### 2.6 Established Python project organization

The application uses separate modules and a `steps/` directory to organize character creation functionality.

Development included Python imports, package structure, module execution, and the distinction between importing a module and importing its functions.

The intention is to keep individual responsibilities manageable rather than allowing one file or class to accumulate too much functionality.

### 2.7 Began implementing character persistence

The application reached the point where it could construct a `Character` object and attempt to write it to a JSON file.

This exposed a serialization problem: Python's JSON encoder does not automatically serialize custom class instances.

The issue was identified and a possible approach using the instance's `__dict__` was explored, but successful serialization remains unverified.

## 3. What works

| Component | Current status |
| :--- | :--- |
| Open5e API requests | Working |
| Class retrieval | Working |
| Class selection | Tested |
| Class feature processing | Implemented |
| Class proficiency processing | Implemented |
| Proficiency level organization | Implemented |
| Background API retrieval | Working via beta endpoint |
| Background filtering | Tested |
| API navigation | Working |
| Character object construction | Reached during execution |

### Important distinctions

#### Class selection

The class selection process has been completed and tested. It retrieves and processes class information and assigns the selected class to the `Character` object.

#### Background selection

Background retrieval and filtering work. However, the complete selection and assignment process has not been confirmed as complete.

#### API navigation

Back, forward, and quit functionality has been implemented. Additional navigation behavior remains under consideration.

#### Character persistence

The application reached the file-writing stage, but successful JSON serialization has not yet been demonstrated.

## 4. What does not work yet

### 4.1 Species API retrieval

**Status:** Unresolved

Species retrieval has encountered recurring API problems.

The exact cause has not been established in the available project summaries. The immediate requirement is to inspect the actual request, response, and error before making changes.

### 4.2 Background assignment

**Status:** In progress

The application can retrieve and filter backgrounds.

The complete process of passing the player's selection into the appropriate function, retrieving the full background information, and assigning it to the `Character` object has not been confirmed complete.

### 4.3 Character JSON serialization

**Status:** Unresolved

The application encountered:

```text
TypeError: Object of type Character is not JSON serializable
```

The problem occurs when attempting to pass a custom `Character` instance directly into `json.dump()`.

A possible serialization approach has been identified, but successful file writing remains unverified.

### 4.4 Complete character creation flow

**Status:** In progress

The individual character creation stages are not yet fully connected into one complete experience.

The introductory instructions, seven instruction sets, stage progression, and incremental saving have been discussed, but the overall workflow remains unfinished.

### 4.5 API filtering and documentation

**Status:** Exploration ongoing

The API's search and filtering functionality has been discovered, but the complete set of filters and queries required for each character creation stage has not been established.

The relationship between the available API documentation and actual data responses requires further investigation.

## 5. Issues along the way

### 5.1 Python imports and module execution

Import syntax and package execution caused confusion during development.

One important distinction is between importing an entire module and importing individual functions:

```python
import steps.step_2
```

```python
from steps.step_2 import *
```

Wildcard imports are discouraged because they make names less explicit and harder to trace. The lesson is to verify Python syntax and understand the execution context before changing working project files.

### 5.2 API response format differences

The background API investigation exposed a difference between the regular V2 endpoint and the beta V2 endpoint.

The regular endpoint returned HTML where JSON was expected. Using the beta endpoint resolved the immediate retrieval problem.

This demonstrated the importance of inspecting actual responses instead of assuming every endpoint behaves identically.

### 5.3 JSON serialization

The `Character` object could be constructed, but Python's JSON encoder could not automatically convert that custom instance into JSON.

This exposed the distinction between an ordinary dictionary and an instance of a custom Python class.

The issue remains unresolved.

### 5.4 Character navigation and state preservation

While implementing API navigation, returning to a previous location sometimes caused the application to advance unexpectedly.

This raised a larger design consideration: navigation should not accidentally modify the character or discard information.

The proposed master-command idea is intended to provide consistent control throughout the application.

### 5.5 Managing complexity

As functionality grows, individual methods may need to handle API retrieval, input, validation, processing, and error handling.

The preference is to separate responsibilities into smaller functions and modules rather than allowing the `Character` class to become an oversized collection of unrelated operations.

The final division of responsibilities has not been decided.

### 5.6 Development and debugging approach

Logging has been used to leave breadcrumbs while debugging.

The general development approach is increasingly focused on understanding the actual data and error before changing code.

This is especially important when working with an API whose returned information can contain nested objects, arrays, and relationships.

## 6. Future features

These ideas describe the broader project. They should not be interpreted as completed functionality or immediate MVP requirements.

### 6.1 Complete character creation

The primary future objective is to connect individual creation stages into a functional walkthrough.

Planned selections include:

- Species
- Class
- Background
- Ability score allocation
- Modifiers and bonuses
- Proficiencies
- Skills
- Equipment
- Spells
- Character statistics

The stages should contribute information to the same `Character` object.

### 6.2 Character editing

The `Character` object should eventually support modifying individual attributes.

This would allow users to change information without restarting character creation. Individual setter methods are one proposed way to support this.

### 6.3 Character inspection

A master inspect command has been considered.

It would allow the player to view the current character while progressing through creation without losing the current position.

### 6.4 Master navigation commands

Potential commands include:

- `back`
- `cancel`
- `inspect`
- `quit`

The goal is to make these commands available throughout the application rather than implementing separate navigation behavior at every prompt.

### 6.5 Saving and loading characters

JSON file persistence is intended to support saving character progress and eventually loading previously created characters.

Returning users should be able to see their saved characters when entering the application.

If no saved characters exist, the application should offer the opportunity to create a new character.

### 6.6 Notes during API exploration

A separate note-taking feature has been considered for the API exploration experience.

Users could save interesting information to standard text files for use outside the application.

These notes would remain separate from the character's saved information.

### 6.7 Character inventory

Inventory or backpack functionality is part of the intended MVP.

The character should eventually retain and manage equipment and other collected items.

### 6.8 Proficiency allocation

A proficiency-point approach has been considered.

Selections made during character creation could determine available proficiency choices or allocation points.

The exact mechanics and implementation remain undecided.

### 6.9 Expanded character mechanics

Additional character functionality may include:

- Calculated ability modifiers
- Hit point management
- Spellcasting limitations
- XP and leveling
- Character abilities and traits

The priority is to build the foundational character functionality before expanding into more involved mechanics.

## 7. API endpoints used

The project uses Open5e API V2.

### 7.1 Classes

**Status:** Retrieved and implemented

Classes collection:

```text
https://api.open5e.com/v2/classes/
```

Individual class pattern:

```text
https://api.open5e.com/v2/classes/{key}/
```

Example query:

```text
https://api.open5e.com/v2/classes/?name__iexact=Wizard
```

Search and filtering parameters discussed include:

| Parameter | Purpose |
| :--- | :--- |
| `search` | Search using a term |
| `name__iexact` | Exact, case-insensitive name match |
| `name__contains` | Partial name matching |
| `key` | Search using a unique key |
| `is_subclass` | Filter subclasses |

The class retrieval and processing functionality has been implemented.

### 7.2 Backgrounds

**Status:** Retrieved using beta endpoint

The project encountered problems with the regular V2 backgrounds endpoint returning HTML instead of JSON.

The beta V2 endpoint was used successfully to retrieve background information.

> The exact beta URL was not preserved in the available summaries. Recover it from the working source code rather than guessing.

Background fields inspected include:

- `name`
- `description`
- `type`
- `suggested_characteristics`
- `display_name`

### 7.3 Species

**Status:** Retrieval unresolved

Species resources were explored through the API.

The investigation identified relationships between species, subspecies, and traits. However, the exact endpoint URL and successful retrieval implementation were not established in the consolidated material.

### 7.4 Other API resource categories

The following resource categories were encountered during API exploration:

| Category | Intended relevance |
| :--- | :--- |
| Spells | Character spell information |
| Weapons | Equipment and combat |
| Armor | Equipment and defense |
| Languages | Character language selections |
| Alignments | Character alignment |
| Ability skills | Skills and abilities |
| Conditions | Character conditions |
| Damage types | Combat mechanics |
| Creatures | General D&D reference |
| Classes | Character class information |
| Backgrounds | Character background |
| Species | Character species |
| Rules | Game mechanics |
| Documents | Source material and reference |
| Item sets | Equipment and item collections |

These are resource categories encountered during exploration, not a confirmed list of endpoints used by the application.

Official documentation: [Open5e API Documentation](https://api.open5e.com/)

## 8. Overall project status

### Development snapshot

**As of December 7, 2026**

| Project area | Status |
| :--- | :--- |
| API exploration | Ongoing |
| API navigation | Working |
| Class retrieval | Working |
| Class selection | Completed and tested |
| Class feature processing | Implemented |
| Class proficiency processing | Implemented |
| Background retrieval | Working |
| Background filtering | Working |
| Background assignment | Unconfirmed |
| Species retrieval | Unresolved |
| Character object | Established |
| Character JSON serialization | Unresolved |
| Character creation instructions | Planned |
| Seven instruction sets | Conceptually identified |
| Complete creation workflow | In progress |
| Incremental saving | Proposed |
| Character loading | Future functionality |
| Inventory management | Future functionality |
| Character editing | Future functionality |

### Immediate development priorities

1. **Resolve species retrieval.** Establish why API requests are failing and confirm the returned data structure.
2. **Complete background assignment.** Connect working retrieval and filtering functionality to the `Character` object.
3. **Resolve character serialization.** Establish a reliable way to save `Character` instances as JSON.
4. **Connect character creation stages.** Build toward a functional guided creation process that preserves information collected at each stage.

These priorities reflect outstanding work identified in the project discussions, not a requirement to tackle everything simultaneously.

### Project philosophy

The project is an opportunity to apply existing software development experience while learning Python through a real application.

The emphasis is on understanding how the pieces work together:

- API communication
- Data retrieval and processing
- Python modules and functions
- Object-oriented programming
- Data structures
- Character architecture
- File persistence
- Application navigation

The developer should drive the implementation and architectural decisions. The goal is to understand the system being built, not simply produce code that works.

**Slow is steady; steady is fast. Accuracy over speed.**

## Documentation note

This README distinguishes implemented functionality from proposed features.

Some exact implementation details, particularly the beta backgrounds URL and the species request, were not preserved in the thread summaries. These details should be recovered from the actual project files before being documented as verified implementation details.

## Addendum: API navigation prototype

The `final_project_lewis.py` file contains an attempt to navigate the Open5e API to inspect information. Run it from the `Character_Creation` directory:

```bash
python3 final_project_lewis.py
```

The script requests the Open5e API V2 root endpoint and displays the response as formatted JSON. It then asks whether to save the response and whether to continue, go back, or quit. When continuing, it presents response keys as menu choices and uses the selected value for the next request. The back command uses a history list to return to a previous URL.

This navigation attempt is incomplete. The menu presents keys from the API response without distinguishing navigable URLs from other response data, so not every selection can be used as the next request URL. It remains an API exploration prototype rather than a complete or reliable way to browse API information.
