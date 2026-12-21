# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](http://keepachangelog.com/en/1.0.0/)
and this project adheres to [Semantic Versioning](http://semver.org/spec/v2.0.0.html).

## [9.9.0] - 2026-12-17

- Add extra tests for direct award bundle creation
- Convert empty strings correctly to None instead of the string None
- Move user update to login endpoint instead of auth backend
- Fix model fields
- Wrap update user params in transaction
- Update user params during login to sync user info from eduid
- fix: block moving badgeclass/issuer/faculty to another institution (#422)
- Remove unnecessary comments/commented code
- Remove unused email_items property on BadgeUser
- Add test verifying direct award with different email casing works
- Support matching direct awards to users with different email casing
- Add filter to exclude private and archived badges in badges response
- Remove unused import
- Remove unused dependencies
- Remove unused backports.csv package and CSVDictRenderer
- Bump Django to latest patch
- Tell ty where the project root is
- Ensure email addresses in tests are fake/safe
- Add test to ensure grade_achieved is set on DirectAward
- Update Docker setup
- Remove unused testserver command and settings
- Ensure badgr database user has permissions to create test database
- Move some docs into docs directory

## [9.8.0] - 2026-12-09

- fix: prevent mass assignment via provisionment data field (#418)
- chore: removed unused version.py files
- Compare emails lowered in Direct Award checks
- Bump used setup-python action
- Remove authentication requirement for teacher setup
- chore: remove get_version function as it is not used anywhere
- Remove semver dependency, replace with str.join
- Add filter for public institution
- Add permission check for viewing user provisionments
- Add decorator to block students
- Fix grade_achieved not being passed during direct award
- Add institution type other
- fix: use defusedxml to prevent xxe in uploaded SVGs (#398)
- fix(graphql): guard currentUser/enrollment resolvers against anonymous users (#411)
- chore: updated changelog

## [9.7.0] - 2026-11-23

- EB-8 Update earned direct award email template with app store buttons (#374)
- Bump cairosvg from 2.9.0 to 2.9.1 (#397)
- Give user in test also may_award permissions
- Improve may_award checks for badge class related objects
- Fix typos in docstrings
- Add strip tags to user provided direct award fields
- Add extra object check to accept user provisionment endpoint
- Bump oauthlib from 4.0.0 to 4.0.1

## [9.6.0] - 2026-11-16

- Improve user checks for users without institutions
- Replace mailpit by mailcrab
- EB-22: changed compose to use mariadb 11.8 instead of mysql (#385)
- Fix update of institution image for mobile endpoint
- Bump djangorestframework from 3.15.2 to 3.18.2
- Bump pillow from 12.3.0 to 13.0.0
- Replace mailhog by mailpit
- Increase allowed institution description length
- Update institution image if issuer specific images exist
- Overwrite institution fields in mobile catalog endpoint for virtual orgs
- Fix image breaking
- Fix return statement
- Overwrite institution data with virtual organisation data

## [9.5.0] - 2026-10-09

- fix: verify jwt id_token to prevent auth bypass and account takeover (#393)
- Hardcode award delete (revocation) error
- Hard code version in setup.py
- Mark md5 usage as not used for security
- Add timeouts get/post with requests
- Enable ruff workflow for all pushes
- Use line between types import grouping
- Resolve or inline-ignore remaining ruff errors
- Add additional ruff ignore rules
- Remove unnecessary middleware
- Apply ruff formatting
- Apply ruff fixes
- Update coverage settings
- Update ruff configuration
- Bump ruff action and also check formatting
- Bump checkout action to 7.0.1
- Remove unused files
- Bump urllib3 from 2.7.0 to 2.8.0
- Bump oauthlib from 3.2.2 to 4.0.0

## [9.4.0] - 2026-09-24

- Add decorator to only show own enrollments
- Filter catalog badge classes on archived false
- Check user when rejecting terms
- Add IsBadgeInstanceOwner permission class for BadgeInstanceCollectionDetail
- feat(backpack): expose user name and email in award detail response (#383)
- Add filter to only show open requests

## [9.3.0] - 2026-09-10

- Create orm-schema-review.yml
- fix(mobile): re-added Q import and catalog API response example
- Apply suggestion from @153957
- fix: re-added removed fields in catalog view for backwards-compatibilty
- chore: revert removal of catalog swagger response example
- Revert removal of annotation counts but hardcode value
- Raise validation error when awarding with scheduled date in the past
- Raise bad request when trying to award an archived badge class
- Fix argument of signal sender
- Add recipient info to serializer for direct award detail info
- chore: remove hardcoded OpenAPI examples and unused Q import
- perf: slim mobile catalog and move user-specific fields to detail view
- chore: added qrcode requirement such that we see the actual QR code when adding OTP device
- Bump sqlparse from 0.5.4 to 0.6.0
- feat(ob3): added find_badge_instance helper, fixed failing tests.
- chore: updated docker compose to remove ec issuer admin token
- feat: use user's beaerer token in Authroization header instead of EC_ISSUER_ADMIN_TOKEN. The admin token is not needed
- fix: remove TestCredentialsViewGet test case class as it is obsolete
- feat(ob3): added Award serializers as we need other elements than the other serializers offer
- feat(ob3): cleaned up ob3 app as now backpack returns award data via /earner/awards/ endpoint.
- feat(ob3): forward user access token to ec-issuer; add CredentialsView GET so ec-issuer can auth + fetch award JSON for OBv3 mapping.
- refactor(ob3): delegate credential issuance to ec-issuer service
- Remove batch mode conditional before notifying awarders
- Bump cairosvg from 2.7.0 to 2.9.0
- Bump requests from 2.32.4 to 2.33.0
- Move django-upgrade to dev dependencies and bump stub
- Remove unnecessary (and unused) enum/ipaddress backport packages
- Remove six and its usage
- Bump idna from 3.10 to 3.15
- Bump urllib3 from 2.6.3 to 2.7.0
- Remove old apparently outdated comments
- Bump Django to 5.2.17
- Bump pillow from 10.3.0 to 12.3.0
- Bump django from 5.2.13 to 5.2.15
- Bump cryptography from 46.0.5 to 50.0.0

## [9.2.0] - 2026-07-22

Frontend: https://github.com/edubadges/edubadges-ui/releases/tag/v9.2.0</br>
Backend: https://github.com/edubadges/edubadges-server/releases/tag/v9.2.0

- Hide general terms in mobile profile endpoint
- Add badge count to push notifications
- Fix/mobile badge count on android
- Update text referencing python 3.9 to python 3.12
- Chore/clean up unused email template
- Add unique constraint to user provisionment
- Only send push notification if there is a user

> > > > > > > develop

## [9.1.0] - 2026-06-15

Frontend: https://github.com/edubadges/edubadges-ui/releases/tag/v9.1.0</br>
Backend: https://github.com/edubadges/edubadges-server/releases/tag/v9.1.0

- Remove support for and use of baked images
- Refactor badge extension validator to remove dependency on openbadges
- Chore/remove unused badge check helper and endpoints
- Fix path to local serviceaccount json
- Chore/upgrade to django 5.2 and python 3.12
- Chore/update extension validators
- Add dedicated exception in mobile auth backend for terms not accepted
- Add profile endpoint to allowed urls before general terms are accepted
- Add data migration to update historical quality assurance texts
- Only show terms with institution in mobile terms endpoint

## [9.0.1] - 2026-05-07

- Backend: https://github.com/edubadges/edubadges-server/releases/tag/v9.0.1

## [9.0.0] - 2026-03-31

- Backend: https://github.com/edubadges/edubadges-server/releases/tag/v9.0.0
- Frontend: https://github.com/edubadges/edubadges-ui/releases/tag/v9.0.0

## [8.4.1] - 2026-02-05

#### Full GitHub changelogs:

Backend: https://github.com/edubadges/edubadges-server/compare/v8.4...v8.4.1</br>

- Merge branch 'develop'
- Merge pull request #261 from edubadges/feature/add-terms-to-direct-award-endpoint
- Add required terms to direct award detail view
- Merge pull request #258 from edubadges/feature/populate-institution-email
- Merge pull request #260 from edubadges/bugfix/fix-institution-mobile-endpoint-filtering
- Flip filtering logic around to make query faster
- Merge pull request #259 from edubadges/bugfix/institution-mobile-endpoint-use-correct-related-name
- Use correct related name for badgeclass issuer FK
- Add datamigration to populate institution email
- Merge pull request #257 from edubadges/dependabot/pip/django-4.2.28
- Bump django from 4.2.27 to 4.2.28
- Merge pull request #255 from edubadges/feature/add-mobile-institution-api-endpoint
- Add mobile institution api endpoint
- Merge pull request #256 from edubadges/feature/add-mobile-api-endpoint-for-badge-class-detail
- Add mobile api endpoint for badge class detail
- Merge pull request #254 from edubadges/feature/add-terms-to-mobile-catalog
- Add boolean for whether user has accepted the terms
- Add terms to catalog badge class serializer
- Added endpoint to make a badge instance public
- Merge pull request #253 from edubadges/bugfix/fix-entity-id-for-direct-award
- Use entity id for direct awards
- Merge pull request #252 from edubadges/bugfix/fix-creation-of-audit-trail-objects-in-signal
- Merge pull request #251 from edubadges/feature/update-filters-for-mobile-api-catalog-endpoint
- Find direct award and badgeclass on id and not entity_id
- Added grade_achieved in the BadgeInstanceDetailSerializer
- Remove q filter and replace is_micro with institution_type filter
- Updated CHANGELOG for release 8.4
- Updated CHANGELOG for 8.3.3 release
- Merge pull request #250 from edubadges/bugfix/fix-swagger-ui-for-filterable-fields
- Add filter backend globally and locally
- Annotate correct related objects (badgeinstances) #2
- Annotate correct related objects
- Remove source from terms_agreed
- Merge pull request #249 from edubadges/feature/mobile-profile-add-extra-metadata
- Add registration and consent data to user profile
- Replace profile api view with custom one for mobile api
- Merge pull request #248 from edubadges/feature/mobile-catalog-endpoint-with-filtering-and-pagination
- Add schema example
- Add filter class so endpoint can be filtered with query params
- Add catalog list view with pagination
- Merge pull request #247 from edubadges/improve_mobile_api_swagger
- Prefetch related badge instances to minimize queries
- Use slug related field instead of serializer method field
- fix: have badge instance PUT method only allow acceptance and public field
- fix: use for badge-instances/entity_id path one view (BadgeInstanceDetail) and add logic to support PUT method in BadgeInstanceDetail
- chore: improved the swagger doc by adding full models of badge instances, direct award, and collections
- fix: return entity_id's instead of id's of badgeinstances within collections
- fix: mobile API auth to return 401 instead of 403
- Adding .zed to gitignore
- Feat: improve mobile api swagger, initial commit
- Added badge_class_type in mobile API
- Merge pull request #244 from edubadges/bugfix/fix-audittrail-errors
- Add a one-off management command to backfill badgeclass ids
- Select related institution through issuer and faculty
- Fix migration to filter on actual ids
- Merge pull request #243 from edubadges/feature/improve-performance-of-direct-award-audit-trail-endpoint
- Update audit trail signal receiver to set fk relations properly
- Improve performance with select_related and extra filter
- Refactor audit trail api view into a ListAPIView
- Refactor charfields to foreign key relationships
- Added stackable to the badgeclass serializer
- Added grade_achieved to mobile seerializer
- Updated CHANGELOG for release 8.4
- Merge pull request #242 from edubadges/feature/add-linkedin-url-to-mobile-badgeinstance-api-endpoint
- Retrieve faculty directly fro badgeclass issuer
- Add linkedin_url field to badge instance detail serializer

## [8.4] - 2026-01-14

#### Full GitHub changelogs:

Backend: https://github.com/edubadges/edubadges-server/compare/v8.3.3...v8.4</br>

- Merge pull request #239 from edubadges/dependabot/pip/urllib3-2.6.3
- Merge pull request #241 from edubadges/chore/run-django-tests-in-ci-cd
- Update import of urllib
- Bump urllib3 from 1.26.19 to 2.6.3
- Grant privileges to test db user
- Add workflow to run django tests
- Merge pull request #240 from edubadges/chore/fix-tests
- Fix tests for removed constraint for badgeclass
- Fix request data that was no valid json
- Add required badgeclass type to request data
- Disable extension validation in tests
- Fix assertion for showing archived badges in issuer response
- Fix urls and expected response code in institution test
- Remove edit directaward functionality from tests
- Assert correct type
- Fix staff permission in test to show issuers
- Fix broken test helpers for enrollment setup
- Disable auth signals and logging in tests
- Add dedicated settings for testing
- Suppress cssutils CSS validation errors in test environment
- Fix naive datetime defaults in legacy migrations
- Remove setlocale usage and localize email dates in templates
- Fix for MA7QDbnn Added expiration date based on the badgeclass when a user claims a DA See https://trello.com/c/MA7QDbnn/1143-vervallen-edubadge-werkt-niet
- WIP for https://trello.com/c/tsJHRy6A/ After the user is created, the correct staffs can be added as super-user
- Added delete account endpoint for mobile API https://trello.com/c/WYW0JiGA/1105-changes-needed-for-making-apis-mobile-app-ready
- Merge pull request #226 from edubadges/feature/remove-imported-badge-functionality
- Fixes remove-imported-badge-functionality See https://trello.com/c/W4o0VLeC/1132-remove-imported-badge-functionality
- Not needed anymore to increase MAX_URL_LENGTH as Django 4.2.27 fixes this.
- Merge pull request #220 from edubadges/dependabot/pip/django-4.2.27
- Ignore .serena directory
- DA audit traiL: action instead of method
- Filter DA audit trail with method CREATE
- Merge pull request #224 from edubadges/feature/da_audittrail_view
- feat: adding direct award audit trail API used by super users
- Bump django from 4.2.26 to 4.2.27
- Updated CHANGELOG for 8.3.3 release

## [8.3.3] - 2025-12-02

#### Full GitHub changelogs:

Backend: https://github.com/edubadges/edubadges-server/compare/v8.3.2...v8.3.3</br>

- Update to Django 4.2.26
- Updating swagger annotations
- Remove referer header requirement from auth provider views
- Merge pull request #215 from edubadges/feature/reduce_error_logs
- Only allow for super-users to perform impersonation
- Added extra logging to MobileAPIAuthentication
- Slug fields were removed in 2020 from all models
- Catch TypeError when trying to load JSON from imported badge
- Adding DIRS var to TEMPLATES object
- Return 404 in case badgr app is none
- Added is_authenticated checks
- Increase MAX_URL_LENGTH even more, to 16384
- Increased MAX_URL_LENGTH times 4 to be able to exceed 2048 chars which is to low for our use-cases
- Quick fix for Unsafe redirect exceeding 2048 characters
- Do not use SIS authentication for mobile flow

## [8.3.2] - 2025-11-14

#### Full GitHub changelogs:

Backend: https://github.com/edubadges/edubadges-server/compare/v8.3.1...v8.3.2</br>

- Added enrollment endpoint for mobile API
- Merge pull request #210 from edubadges/dependabot/pip/django-4.2.26
- Bump django from 4.2.25 to 4.2.26
- Also apply virtual organization name for reminders
- Merge pull request #209 from edubadges/feature/mail-virtual-organization
- Fix for virtual organization DA email https://trello.com/c/8xUKHT9C/1116-virtuele-organisatie-wordt-niet-getoond-in-de-e-mail
- Fixed CMD in Dockerfile
- Added SELinux flag to app volume, made entrypoint executable

## [8.3.1] - 2025-10-28

#### Full GitHub changelogs:

Backend: https://github.com/edubadges/edubadges-server/compare/v8.3.0...v8.3.1</br>

- WIP for 8zmfgqmL - edubadges per sector
- Transferred openbadges-validator-core to edubadges repo
- Wip for mobile API
- Merge pull request #201 from edubadges/dependabot/pip/django-4.2.25
- Updated reminder mail template to include creation date, improved ear… (#203)
- Bump django from 4.2.24 to 4.2.25
- Merge pull request #199 from edubadges/feature/mobile-api
- Added more mobile endpoints
- Added mobile DirectAward detail endpoint
- Added mobile/api/login example responses
- Merge branch 'develop' into feature/mobile-api
- Merge pull request #200 from edubadges/dependabot/pip/django-4.2.24
- WIP for provisioning users mobile API
- Bump django from 4.2.22 to 4.2.24
- WIP for provisioning users mobile API
- Added default parameters in post processor
- Merge branch 'feature/reminder_unit_test' into develop
- Added discussion questions
- Added endpoint for unclaimed direct awards
- Added badge instance detail endpoint
- First WIP commit for new mobile API https://trello.com/c/WYW0JiGA/1105-changes-needed-for-making-apis-mobile-app-ready
- Fixed test cmd in README
- Updated README to include how to run tests
- Merge pull request #190 from edubadges/feature/impierce_update
- refactor: Move logic for presenting expires_at to serializer
- chore: move tests to the correct place in directory hierarchy
- refactor: Ensure the ExpiresAt can be "never" which isn't a valid datetime
- feat: Only allow unime for demo
- fix: Bring serialized payload in line with reqs for new unime-core
- feat: Add expires_at that is required with new impierce version
- Added missing init file
- Fixed unit tests, updated tests for reminders DA.
- Need to encode string before hashing
- Started adding tests for reminders_direct_awards
- Merge pull request #194 from edubadges/bug/reminders-direct-awards
- Fixed bug in reminders_direct_awards
- Set the issued_on date for accepted assertions When a requested badge is accepted, set the issued_on date of the new assertion with the value of the creation date of the enrollment
- Use preferred linked account for validated name
- Added stdout messages for running reminders_direct_award directly

## [8.3.0] - 2025-07-14

#### Full GitHub changelogs:

Backend: https://github.com/edubadges/edubadges-server/compare/v8.2.0...v8.3.0</br>

- TODO for preferred linked_account for the validated_name
- To sent or not to send
- Resolves ERRORCSSStyleDeclaration: Unexpected token, ignoring upto '
- Merge branch 'master' into develop
- Added not null filter for DA uniqueness
- Added not null filter for DA uniqueness
- Select the faculty type for badge class edit
- Raw query for badgeclasses for possible endorsements
- Merge pull request #191 from edubadges/dependabot/pip/django-4.2.22
- Merge pull request #192 from edubadges/dependabot/pip/requests-2.32.4
- Show terms in details of users https://trello.com/c/1yKFrJkw/1086-overzicht-in-backend-zodat-we-kunnen-zien-of-de-terms-zijn-geaccepteerd
- Raw query to get all issuers from institution
- Archiveren van issuer groepen en issuers https://trello.com/c/e8BlRkvf/1088-kunnen-archiveren-issuergroepen-en-issuers
- Badgeclass met dezelfde naam toestaan https://trello.com/c/PyAwVAyJ/1087-badgeclass-met-dezelfde-naam-toestaan-binnen-issuer
- Bump requests from 2.32.0 to 2.32.4
- Bump django from 4.2.21 to 4.2.22

## [8.2.0] - 2025-06-06

#### Full GitHub changelogs:

Backend: https://github.com/edubadges/edubadges-server/compare/v8.1.0...v8.2.0</br>

- Bump cryptography from 44.0.0 to 44.0.1 by @dependabot in #178
- Bump django from 4.2.17 to 4.2.20 by @dependabot in #177
- Fix mailhog in dockerized environment by @berkes in #180
- docs: Clarify which env vars should or may be set when running with docker-compose by @berkes in #179
- Fix for b0SuWoNC/1072-uitbeiden-insights by @oharsta in #183
- WIP for F0X2cE1G-direct-awards-reminders by @oharsta in #182
- Feature/sis reporting (ETV9MIpW) by @Iso5786 in #184
- Fix for F0X2cE1G by @oharsta in #185
- Feature/auditlog by @Iso5786 in #186
- Bump django from 4.2.20 to 4.2.21 by @dependabot in #188

## [8.1.0] - 2025-04-01

#### Full GitHub changelogs:

Backend: https://github.com/edubadges/edubadges-server/compare/v8.0.1...v8.1.0</br>

- Added full_name for UserType
- Log stacktraces in case of errors
- Increase size deny_reason https://trello.com/c/QwnKTq4l/1056-1406-data-too-long-for-column-denyreason-at-row-1
- Added ins.eppn_reg_exp_format to current institution
- Fix for py1gdK6N https://trello.com/c/py1gdK6N/1057-open-aanvragen-telling-foutief-bij-issuergroep
- Added EXTENSIONS_ROOT_URL to docker compose

## [8.0.1] - 2025-03-11

#### Full GitHub changelogs:

Backend: https://github.com/edubadges/edubadges-server/compare/v8.0.0...v8.0.1

- Fix for TEST issuer groups in catalogus

## [8.0.0] - 2025-03-10

#### Full GitHub changelogs:

Backend: https://github.com/edubadges/edubadges-server/compare/v7.4.2...v8.0.0</br>

- 1XcPzMWl Optie wel tonen EQF/NLQF
- Annotated ValidatorVersion get with method_decorator
- Moved setting up alignment items to after save() of BadgeClass to avoid primary key error in Django 4.2
- Added LOKI_API_URL env var
- Remove directaward detail import
- Removed directaward edit functionality
- Removed unnecessary loki log formatter
- Update to django 4.2.17
- Merge branch 'develop' into feature/django_update_2
- Removed all created by wiggins comments.
- Delete access token when user logs out
- Increased token expiration to 8 hours
- Made access token valid for 2 hours instead of 24 hours. Best practice is to have acceptable short-lived access tokens.
- Added usedforsecurity=False to make explicit that MD5 is not used for security related operations.
- Processed review comments from Ber and Bandit code scanning
- Added django-prometheus dependency and adjusted settings.py
- Upgrade to Django 4.2 and also updating some other dependencies
- Removed djanga loki reloaded
- Use of loki_logger_handler
- Updated loki handler tags
- Fixed Loki handler class
- Import LokiFormatter
- Using loki log handler instead of syslog
- Updated openapi spec for direct award API
- Extending several schemas, adding accept and edit DA to swagger operation list
- Domain should start with acc, and not app for additional syslog log handler
- Quote'd Slog IP
- Fixed variable name
- Added DEBUG_HANDLERS var
- Cleaned up logging
- Added syslog log handler to loggers
- Updating log handlers

## [7.4.2] - 2025-02-19

#### Full GitHub changelogs:

Backend: https://github.com/edubadges/edubadges-server/compare/v7.4.1...v7.4.2</br>

- Fix for undefined name institution
- Update CHANGELOG.md

## [7.4.1] - 2025-02-18

#### Full GitHub changelogs:

Backend: https://github.com/edubadges/edubadges-server/compare/v7.4.0...v7.4.1</br>

- Bugfix for Gi19IFS8
- Bugfix for Gi19IFS8
- Merge branch 'master' into develop
- Merge pull request #172 from edubadges/feature/users-performance
- https://github.com/edubadges/edubadges-server/pull/172#discussion_r1958530038
- Avoid confusing with parameter to make permissions unique
- Inline var for debug
- Updated changelog to release 7.4.0
- WIP for /users
- Merge branch 'develop' into feature/users-performance
- Refactored users query
- WIP for https://trello.com/b/eQ0oyJy4/do-edubadges

## [7.4.0] - 2025-02-17

#### Full GitHub changelogs:

Backend: https://github.com/edubadges/edubadges-server/compare/v7.3.1...v7.4.0</br>

- Removed panda code and dependency
- Faculty staff no super_user
- Merge pull request #171 from edubadges/feature/fix-duplicate-staff-seed
- feat: Avoid duplicate staff membership errors when seeding
- Merge pull request #170 from edubadges/feature/seed-richer-badges
- Raw users query
- fix: With persisted data, seeds might crash on previously added data
- fix: Don't assume id 1 for badgrapp. When resetting db, it will increment
- fix: Update memcached ENV var, it must be the host:port
- WIP: let seed command fail with errors when it fails
- feat: Add account and badge-instances for student19, demo user
- feat: Add alignment items to several BadgeClasses
- chore: Ensure we don't wipe the database between docker-runs.
- feat: Add a longer, more representative text to criteria in badgeclass
- feat: Add quality assurance to half of the seeded badge-classes
- feat: Add some supervision attributes to the seeds
- feat: Add markdown to badgeclass' description
- New faculties query
- WIP for Issuers query
- Merge branch 'develop' into feature/api-errors-vDlEehUb
- Reverted deletion of super user permission
- Fixed typo for direct_award_audit_trail direct_award_audit_trail() missing 1 required positional argument: 'direct_award_id'
- Fixes for key errors
- Reverted test2
- Added un_successful_direct_awards in response
- Merge branch 'develop' into feature/api-errors-vDlEehUb
- Ignore super users
- WIP for https://trello.com/c/vDlEehUb/
- WIP on catalog performance
- WIP on catalog raw query
- Daniel broke things...
- Resolves 1014-uitbreiden-management-query
- Merge pull request #168 from edubadges/feature/unvalidated-backpack-users-QBYKFZVm
- Updated seed data
- WIP on raw queries
- Small changes after PR review
- WIP for more raw queries
- Redirect to validate name client side
- WIP for QBYKFZVm
- WIP for raw queries
- PoC for raw queries instead of graphQL
- Query edubadge account

## [7.3.1] - 2025-01-27

#### Full GitHub changelogs:

Backend: https://github.com/edubadges/edubadges-server/compare/v7.3.0...v7.3.1</br>

- Merge pull request #166 from edubadges/feature/sphereon-random-offer-id
- Merge pull request #165 from edubadges/feature/docker-compose-fix
- Feat: Make the offer-id unpredictable for sphereon
- Chore: Ensure memcached is started before running migrations etc.
- Bugfix for Trello: 987

## [7.3.0] - 2024-12-18

#### Full GitHub changelogs:

Backend: https://github.com/edubadges/edubadges-server/compare/v7.2.0...v7.3.0</br>

- Added the option to award edubadges to learners using their mailaddress. This mailaddress should match the one used for eduID.
- Added an option to change the contact mailaddress of the institution.
- Changed mimimal SBU hours (for MBO only) to 80, in steps of 80 with a default of 240 SBU.
- Improved the options to issue on behalf of other organisations.
- New options in the issuergroup functionality to better support virtual organisations.
- Remodelled the placement of logo's of institution, issuergroup and issuer.
- Improved application performance by reducing UI-bundle size.
- Fixed bug when claiming edubadges from other organisations.

## [7.2.0] - 2024-11-13

- Bugfix for single value educationProgramIdentifier.
- Merge pull request #158 from edubadges/revert-156-feature/eppn-email-956.
- Updated graphene-django version to 3.2.2.
- Allow for recipient mail Direct Awards.
- DirectAward can also be owned by recipient_email.
- We don't create welcome badges anymore.
- Added sample_direct_award template for email only.
- Formatter rules.
- Bugfix for assumptation that user has always eppn values.
- Issue #964: direct-award-geen-check-onderwijsinstelling.
- Validated name is only requirement for direct award.
- Fetch DirectAwards by email if bundle type = 'email'.
- We dont use email blacklisting.
- WIP Issue #956: uitreiken-op-prive-mailadres-mogelijk-maken
- Fix issue #961: migration-surf-issuergroups-to-type-test.
- Bugifx for None image_url faculty.
- Create radon.yml.
- Merge pull request #154 from berkes/feature/docker-python-bump.
- Merge pull request #153 from edubadges/feature/extra_eppn_directaward.
- feat: Upgrade python from 3.8 to 3.9 in our app Docker image.
- Merge pull request #152 from edubadges/feature/session_exp.
- Update README.md.
- Added EPPN to badge_assertions in GET directaward bundle.
- Create ruff.yml.
- Create audit.yml.
- Update codeql-analysis.yml.
- Create bandit.yml.
- fix: This tiny rascal kept me busy for days: credentialDataSupplierInput, not Credential.
- feat: Document all attributes and enum items for Educredential.
- feat: Add Glossary for OBv3.
- Migrate all institutions to enable virtual_organization_allowed.
- Default virtual_organization_allowed true.
- Added SESSION_COOKIE_AGE and ruff.toml.
- feat: Add shared network to docker-compose to connect w veramo-agent.
- feat: Attempt to add a debug logger.
- Fix: Ensure payload for sphereon backend is correct.
- refactor: Use the generic ObjectDoesNotExist to avoid pyright error.
- feat: Print offer from Veramo in QR code.
- feat: Extract QR image generation into private method.
- feat: Allow importing of seeded badges for Team Edubadges.
- Issue #942: usecase-uitgeven-surf.
- Issue #944: advanced-issuergroup-functionaliteit.
- Issue #940: sector-kunnen-selecteren-in-de-issuergroup-case-aeres.
- fix: Allow migrations to create indexes that are guaranteed to be under 3072.
- feat: Docker compose with required services.
- Fix unclosed quote in example env var file.

## [7.1.0] - 2024-10-10

- Use of settings vars instead of looking up env vars again.
- Added audit trail for changing validated name.
- Fix for informal MicroCredential (#147).
- BOk2vwtM : Used env vars insteaf of social app db table.
- Improper Input Validation (pentest 2024).
- Disable graphql introspection.
- Searching for badge instances leads to 500 error.
- Tonen kwaliteitskader in de catalogus.
- Uitbreiden query awarded edubadges overview.
- Bugfix superuser.
- Save required extensions if not present.
- Merge pull request #142 from edubadges/feature/directaward_audit.
- Bump cryptography from 42.0.4 to 43.0.1.

## [7.0.0] - 2024-08-14

- fix: Add a type:image to the image payload in our credential request.
- WIP for migration studyload to time-investment for non MBO badges.
- Formal badges are regular badges.
- Update requirements.txt.
- WIP for Banner on login screen.
- fix: New SSI-agent offer response is not JSON but plain text.
- fix: Rename forgotton variable.
- fix: use OfferId, instead of subjectId for impierce ssi-agent.
- fix: Make payload for verification request compatible with ssi-agent.
- Changed endpoint in reference with agent.poc9.eduwallet.nl.
- For private badges we don't require studyload / ects.
- Use JS constants for microcredentials in migration.
- As-is first draft of migration of micro-credential.
- Merge branch 'master' into develop.
- TimeInvestmentExtension is optional for Extra Curricular.
- Expose country_code in institution graphql.
- Added InstitutionCountryExtension.
- Added country code for institutions.
- Force login after logout.
- Added new performant query for requested edubadges.
- Re-enabled BadgeExtensionValidator.
- Temporarily disable validator for extenstions.
- WIP on no-cache for versions/info.
- Added new performant query for requested edubadges.
- Refactored tags.
- Quick - but not final - fix for slow Requested Badges query.
- added more metadata to public bagde class.
- Increased participation.
- Store assessment_types in one column instead of many-to-many.
- Updated gitignore.
- Save grade achieved from requestedbadges.
- Added grades to sample DA.
- Grade required flow.
- Allow for updates of new required fields after assertions are awarded.
- Server side badge class validation.
- WIP for refactoring validation.
- Added extra info for public badge endpoint.
- WIP for extended server side error handling.
- Insights new badge class types.
- criteria_url is no more....
- Tag values in badge overview.
- Added migration for institutions is_micro_credentials_enabled.
- WIP for new badge class forms.
- Institution has badge class tags.
- Extra badge class fields.
- Feature toggle micro_credential.
- Expose badge_class_type.
- Added badge_class_type for new forms.
- Narrow search issuers.
- Management query for issuers.
- Bugfix for query awarded badges.
- Added EPPN to admin views.
- Bump django from 3.2.24 to 3.2.25.
- Bump pillow from 10.2.0 to 10.3.0.
- Bump sqlparse from 0.4.4 to 0.5.0.
- Bump urllib3 from 1.26.18 to 1.26.19.
- Bump djangorestframework from 3.14.0 to 3.15.2.

## [6.10.0] - 2024-02-23

- Synced insights query with management query.
- Upgraded to pillow 10.2.0.
- Optimise management query.
- Admins are super-users.
- Assertions overview query.
- Added total direct award.
- Bugfix for 0 claimrate.
- Query for awarded backpacks.
- Upgraded to latest mysqlclient.
- Bump cryptography from 41.0.4 to 42.0.0.
- Bump django from 3.2.20 to 3.2.24.
- Added issuer and image info to the credential endpoint.
- JSON response for QRcode.
- Bump pycryptodome from 3.18.0 to 3.19.1.
- Added OB3 endpoint.
- Added feature flag for ob3 integration.
- Fix for broken badge query in admin view.
- Bump cryptography from 41.0.4 to 41.0.6.
- Micro-credentials badges.
- Assertion query.
- Added raw query for counts user / assertions.
- Added queries for re-use.

## [6.9.0] - 2023-10-23

- Added micro-credentials count query.
- Code warning resolved.
- Updated mail template requested edubadge.
- Clear cache after resending direct awards.
- Formatted code.
- Badgeoverview query.
- Bugfix for awarding denied enrollments.
- Added institution admins query.
- Do not select direct_awards that are revoked or deleted.
- Return assertions in the direct_award_bundle endpoint.
- Customized documentation Swagger.
- Ensure the direct_award_bundle can only be retrieved with the correct permission.
- Endpoint for SIS API to retrieve DA bundle info.
- Include delete unclaimed DA's in external API.
- Differentiate between unclaimed and deleted diract awards.
- Delete at DA.
- Clear cache after deletion of DA.
- Send mail after direct award deleted.
- Added manage command to delete direct_awards with status 'Delete' and 'Delete_at'.
- Align insight numbers and login numbers.
- Differtiate between direct_awarded and self_request assertions.
- Added authentication logging.
- Exclude create Direct Award from CSRF filter.
- Changed the mail messages for awarded badges.
- Fix datetime warnings in scheduling direct awards.
- Do not display sis integration for new institutions.
- Bugfix for new institution.
- Bump urllib3 from 1.26.17 to 1.26.18.
- Bump pillow from 9.3.0 to 10.0.1.
- Bump urllib3 from 1.26.15 to 1.26.17.
- Bump cryptography from 41.0.3 to 41.0.4.
- Bump cryptography from 41.0.0 to 41.0.3.
- After python 3.9.16 update: urllib3==1.26.15
- Bump cryptography from 39.0.1 to 41.0.0.
- Bump django from 3.2.19 to 3.2.20.

## [6.8.1] - 2023-06-29

- Bugfix for new institution.
- Do not display sis integration for new institutions.

## [6.8.0] - 2023-06-05

- Bugfix for teacher security.
- Date reminder.
- Added SIS related fields to DirectAwardBundle.
- Support for client_credentials flow in API.
- Added SIS integration fields to Institution.
- Added redirect URL for swagger OIDC authentication.
- DRF-spectacular extension inline-serializers.
- Added API authorization.
- Hide image API in swagger.
- Formatter.
- Clean up cache for scheduled direct awards.
- Added manage job for awarding scheduled awards.
- Scheduled at is optional.
- Fixed Wrong use of CORS header.
- Added scheduled_at and status to direct award bundle.
- Resend unclaimed direct awards.
- Server side for allowing more then one program identifier.
- Bump cairosvg from 2.5.1 to 2.7.0.
- Bump django from 3.2.17 to 3.2.19.
- Bump cryptography from 3.3.2 to 39.0.1
- Bump sqlparse from 0.2.2 to 0.4.4.
- Bump requests from 2.24.0 to 2.31.0

## [6.7.0] - 2023-02-27

- Issued_on date for assertion is direct_award created_at.
- Revoked assertions are no longer claimed.
- Updated mail templates.
- Delete old / duplicated user provisionings.
- Added linkedin_org_identifier to institution.
- Bump django from 3.2.16 to 3.2.17 .
- Insights type badgeClass.
- Signal the UI for revalidation of the name.

## [6.6.0] - 2023-01-16

- Backward incompatibility bugfix for swagger.
- Added help txt to regexp institution.
- After upgrade to django 3.2.16 templates were broken.
- Bump django from 3.2 to 3.2.16.
- Upgrading Pillow 9.2.0.
- Fixed deployment.
- Query for all unclaimed direct awards.
- New command delete_expired_direct_awards.
- Superuser interface backend changes.
- Added logging to scheduled cron job.
- Bugfix for ignoring institution.alternative_identifier in direct award.
- Bugfix for new backpack users.

## [6.5.0] - 2022-10-31

- Exclude expired badge assertions in insights.
- Exclude the free welcome badge in insights.
- Insights: fixed null value due to missing language
- Only select validated assertions in insights.
- Exclude welcome badges in the count of the login screen.
- Update earned_direct_award.html.
- Update base.html.
- Minor changes in the mail templates.
- Explicit version of importlib-metadata.
- Imported concentricsky modules which are no longer available on GitHub.
- Loosened dependency for pytz.
- Bump celery from 4.1.1 to 5.2.2.
- Bump pillow from 8.3.2 to 9.0.1.
- Bump django-celery-results from 1.0.1 to 2.4.0.
- Added revoked before.
- Do not filter on institution if super_user.
- Super users can select institutions in the insights.
- Changed insights queries with group by month.
- WIP on selecting insight based on year and total.
- Bump django-celery-results from 1.0.1 to 2.4.0.

## [6.4.0] - 2022-08-22

- Validation error description.
- Check the Eppn reg exp format.
- Expose eppn_reg_exp_format in Institution.
- Added Direct Award entity in admin view.
- Badgclass option to disable Invite people to enroll.
- changed mailsubject for Direct Awards.

## [6.3.0] - 2022-07-18

- Allow for issuer name changes after assertions have been created.
- Evidence URL is only required when dictated by the badgeclass.
- Refactored cache deletion endorsements.
- Check permissions in delete endorsement.
- Store requested_by in endorsement.
- Resend endorsement mail.
- Sending endorsement email on accept, reject and create.
- Store rejection reason for endorsements.
- Return entityId for public API.
- Check permissions on endorsements.
- Retrieve badge class endorsements in public assertion api.
- Added support for endorsements.
- New endpoint for 3rd parties to validate ownership of badges (OB 2.1).

## [6.2.0] - 2022-05-16

- Added extra edubadge type filter option in badgeclass overview screen.
- Hide description in related educational framework behind a read more.
- Added more languages of instruction options.
- Related educational framework URL is optional for pilot microcredential badgeclasses.
- Studyload is between 3-30 ECTS for pilot microcredential badgeclasses.
- Bump django from 2.2.26 to 2.2.28 .
- Changed and migrated default languages for institution.
- Ability to disable direct awards for badge classes.
- Send mail if a badge_instance is revoked.
- Serialize is_micro_credentials into database.
- Added option badge class is_micro_credentials.
- Added alternative identifier for institutions.

## [6.1.0] - 2022-03-21

- Small improvement to notifications mail.
- Use the tight URL in notifications.
- Bigfix for wrong url in notifications.
- Added notification template.
- Fetch user notifications through graphene API.
- Storing notification preference per user.
- Allow for student evidence required after assertions.
- Store narrative on the enrollment.
- Added evidence and narrative required for student enrollment on badgeclass.
- Added on behalf fields for faculty.

## [6.0.0] - 2022-02-21

- Changed subject of earned emails and several minor other email tekst.
- Added issuing on behalf of issuer groups.
- Added LTI functionality.

## [5.4.0] - 2022-01-17

- Bump Django from 2.2.24 to 2.2.26
- Bump pillow from 8.3.2 to 9.0.0

## [5.3.0] - 2021-12-20

- Minor changes to the information in the mail temlates.
- Added remark to make your edubadges public in the confirmation mail.
- First logout to prevent missing authCode.
- Badgeclass with not revoked assertions is limited updateable.
- Upgraded openbadges.
- Upgrade pypng.
- Added support for signed JWT's in the baked image.
- Do not return archived issuers.

## [5.2.0] - 2021-11-15

- New submodule commits.
- Bugfix for non-unique deny reason enrolllment.
- Check provisionments.
- Added deny_reason to enrollment.
- Proxy call to validator git info.
- Added backpack user count to insights.
- Use connect domain for SURF default.
- Maintain whitelisted url's from Django admin view.
- Imported badges unique for users.
- Fix for multiple whitelisted domains.
- Force build.
- Added public_institution to hide institutions from catalog.

## [5.1.0] - 2021-10-18

- Validate imported badge.
- Added import external open badge functionality.
- New endpoint to delete users by institution admins.
- Do not convert SVG to images for watermark.
- Use the new endpoint in eduID for EPPN's.
- Upgraded graphene django as incompatible with OTP django-object dependency.
- Added 2FA to admin site.
- Allow impersonation by super users.
- Award non-formal edubadge with no validated name.
- Include archived status in catalog.
- If there are validated names, use them.
- Bugfix case-sensitive EPPN rel 5.0.1.
- Added collection functionality to backpack.
- Added evidence information to direct_awards.
- Either Dutch or English attribute is required.
- Added offline exporting JS.
- Bugfix for AnonymousUser does not have is_student.
- Do not fetch accepted enrolments.
- Use database counts for the insights module.
- Updated dependency Pillow.

## [5.0.0] - 2021-08-30

- Added feedback option.
- Overview of all open requested edubadges.
- Bugfic: multiple emails from same provider are allowed.
- Use cron for scheduling.
- Delete expired direct_awards.
- Clear cache after denied enrollment.
- Migration for formal non-MBO StudyLoad extensions.
- New extension TimeInvestment.
- Show denied enrollments.
- Bugfix for multiple invites.
- Send emails async for direct awards.
- Non-formal badges can be awarded to users with validated name.

## [4.2.0] - 2021-07-19

- Updated dependency Django

## [4.1.0] - 2021-06-21

- Added an option to the badgeclass to make Narrative and Evicence mandatory.
- Expose new badgeclass attributes in graphql.
- Always retrieve EPPN and Schac homes.
- Updated dependencies Django and Pillow.

## [4.0.0] - 2021-05-31

- Better error message if there are no terms.
- UID has changed.
- Added safe checks to str method.
- Badgeclass drives allowed institution.
- Added allowed institutions to badgeclass.
- Allow awarding and approval of badges of other institutions.
- Revoked assertions do not account for in edit permission.
- Added award other institutions columns.
- Allowed inistitutions to award badges to.
- Added a new demo environment setting to test and experience the edubadges platform.
- Fix the transparancy of composite images in watermark badgeclass image.

## [3.1.0] - 2021-05-03

- Added multi-language support for images
- Added badgeclass counter in catalog
- Updated Django, Pillow
- Issuer must be part of a faculty
- Added direct_awarding_enabled to institution
- Added direct_award graphene endpoints
- Fixed provisionment email institution admin not sent
- Added fetching EPPN from eduID
- Added endpoints for revoking assertions and direct awards in bulk
- Multi langual Name change is allowed if the name is empty
- Added is_demo field to badgr_app
- Name is not required in evidence
- Fixed issues with special characters in names

## [3.0.0] - 2021-03-15

- Added multilanguage fields for Institution, Issuer Group & Issuer
- Added public endpoints for catalog

## [2.1.3] - 2021-03-01

- Bugfix eduID
- Added usage reporting.

## [2.1.2] - 2021-02-15

- Adds archiving option to Issuer Group
- Adds swagger api documentation
- Adds evidence and narrative to assertion data

## [2.1.1] - 2021-01-18

- Added bilangual email (NL/EN).
- Adds archiving option to Badgeclass and Issuer

## [2.1.0] - 2020-12-28

- Added endpoints for public institution page.
- Added English and Dutch language options for description fields.
- Added option to indicate if an institution supports formal, non-formal or both badgeclasses.
- Extended logging.
- Better handling of duplicate issuer names.
- Added institution name to endpoints.
- Updated cryptography from 2.3 to 3.2.
- Several bug fixes.
