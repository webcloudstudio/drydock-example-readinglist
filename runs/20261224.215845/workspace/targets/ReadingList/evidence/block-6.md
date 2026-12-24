# Evidence: Block 6 · Feature (block-6)

- block type: block
- date: 2026-12-24
- resulting state: closed/verified
- story points (combined assembled cost): 7096
- execution id: -

## Stories built
- Provide automated tests covering adding, listing, removing, and rejecting books. (automated-tests) [story]

## Missing context
- stack: pytest

## Stacked context
- stack: python_compact.md (SP 1490)
- compass: COMPASS.md (SP 800)
- implements: FEATURE-AutomatedTests.md (SP 954)
- context: ARCHITECTURE.md (SP 1851)
- context: DATABASE.md (SP 1965)

## Pre-build acceptance observation
- GREEN (prepassed): d74dfe73-9783-54df-8745-db25b38d49e7 (FEATURE-AutomatedTests.md)
  intent: The pytest suite is present at the application root and collects the behavior tests without executing any product code beyond import.
  return code: 0
  stdout:
    tests/test_book_entry.py::test_post_books_returns_201
    tests/test_book_entry.py::test_post_books_body_carries_submitted_title_and_author
    tests/test_book_entry.py::test_post_books_body_id_is_an_integer
    tests/test_book_entry.py::test_post_books_body_has_exactly_id_title_and_author
    tests/test_book_entry.py::test_post_books_preserves_unicode_and_internal_spacing
    tests/test_book_entry.py::test_two_posts_receive_distinct_ids
    tests/test_book_entry.py::test_posted_book_is_read_back_from_store_with_submitted_values
    tests/test_book_entry.py::test_two_posts_appear_in_store_in_insertion_order
    tests/test_book_entry.py::test_create_book_service_returns_stored_row_with_submitted_values
    tests/test_book_entry.py::test_create_book_service_row_is_listed_by_store
    tests/test_book_entry.py::test_create_app_opens_store_once_and_exposes_handle
    tests/test_book_entry.py::test_create_app_registers_post_on_books_route
    tests/test_book_entry.py::test_database_dsn_prefers_database_url_over_path
    tests/test_book_entry.py::test_database_dsn_falls_back_to_database_path
    tests/test_book_entry.py::test_database_dsn_defaults_to_data_app_db
    tests/test_book_entry.py::test_application_is_flask_instance
    tests/test_book_list.py::test_get_books_returns_200
    tests/test_book_list.py::test_get_books_body_is_a_json_array
    tests/test_book_list.py::test_get_books_items_have_exactly_id_title_and_author
    tests/test_book_list.py::test_added_book_appears_with_its_title_and_author
    tests/test_book_list.py::test_books_listed_in_the_order_they_were_added
    tests/test_book_list.py::test_full_list_is_in_ascending_id_order
    tests/test_book_list.py::test_listing_twice_returns_the_same_order
    tests/test_book_list.py::test_rejected_submission_does_not_appear_in_list
    tests/test_book_list.py::test_list_books_service_returns_rows_in_insertion_order
    tests/test_book_list.py::test_list_books_service_excludes_a_removed_book
    tests/test_book_remove.py::test_delete_existing_book_returns_204
    tests/test_book_remove.py::test_delete_existing_book_returns_empty_body
    tests/test_book_remove.py::test_deleted_book_is_absent_from_next_list_read
    tests/test_book_remove.py::test_deleted_book_is_absent_from_store
    tests/test_book_remove.py::test_delete_removes_only_the_named_book
    tests/test_book_remove.py::test_remaining_books_keep_insertion_order_after_a_removal
    tests/test_book_remove.py::test_removed_book_is_not_returned_by_a_later_list_read_after_repeat_reads
    tests/test_book_remove.py::test_repeat_delete_returns_404
    tests/test_book_remove.py::test_repeat_delete_body_has_non_empty_error_string
    tests/test_book_remove.py::test_delete_of_unknown_id_returns_404
    tests/test_book_remove.py::test_delete_of_unknown_id_body_has_error_field
    tests/test_book_remove.py::test_delete_with_non_numeric_id_returns_404_json
    tests/test_book_remove.py::test_delete_with_zero_id_returns_404
    tests/test_book_remove.py::test_delete_with_signed_id_returns_404
    tests/test_book_remove.py::test_delete_book_service_returns_removed_id
    tests/test_book_remove.py::test_delete_book_service_returns_none_for_missing_id
    tests/test_book_remove.py::test_delete_book_service_removed_row_is_not_listed
    tests/test_book_validation.py::test_empty_title_returns_400
    tests/test_book_validation.py::test_empty_title_body_has_non_empty_error_string
    tests/test_book_validation.py::test_empty_author_returns_400
    tests/test_book_validation.py::test_empty_author_body_has_non_empty_error_string
    tests/test_book_validation.py::test_whitespace_only_title_is_rejected
    tests/test_book_validation.py::test_whitespace_only_author_is_rejected
    tests/test_book_validation.py::test_missing_title_key_is_rejected
    tests/test_book_validation.py::test_missing_author_key_is_rejected
    tests/test_book_validation.py::test_non_object_body_is_rejected
    tests/test_book_validation.py::test_non_string_title_is_rejected
    tests/test_book_validation.py::test_rejected_submission_is_not_stored
    tests/test_book_validation.py::test_valid_submission_still_returns_201
    tests/test_book_validation.py::test_title_with_surrounding_spaces_is_accepted_and_stored_as_submitted
    tests/test_book_validation.py::test_validate_book_accepts_non_empty_values
    tests/test_book_validation.py::test_validate_book_reports_empty_title_reason
    tests/test_book_validation.py::test_validate_book_reports_empty_author_reason
    tests/test_book_validation.py::test_validate_book_checks_title_before_author
    tests/test_book_validation.py::test_validate_book_error_is_a_value_error
    tests/test_book_validation.py::test_create_book_service_rejects_empty_title_without_storing
    tests/test_book_validation.py::test_create_book_service_rejects_whitespace_author_without_storing
    tests/test_foundation.py::test_create_app_returns_flask_instance
    tests/test_foundation.py::test_create_app_returns_a_new_application_each_call
    tests/test_foundation.py::test_create_app_registers_only_the_book_routes
    tests/test_foundation.py::test_web_client_exposes_request_methods
    tests/test_foundation.py::test_web_client_application_has_testing_enabled
    tests/test_foundation.py::test_web_client_unknown_route_returns_404
    tests/test_foundation.py::test_check_environment_reports_no_problem_for_present_module
    tests/test_foundation.py::test_check_environment_reports_missing_module_by_name
    tests/test_foundation.py::test_require_environment_returns_false_for_missing_module
    tests/test_foundation.py::test_require_environment_returns_true_when_satisfied
    tests/test_foundation.py::test_check_environment_reports_old_python_version
    tests/test_foundation.py::test_runner_is_valid_posix_sh_syntax
    tests/test_foundation.py::test_runner_exits_nonzero_when_environment_missing
    tests/test_foundation.py::test_runner_is_present_at_application_root
    
    77 tests collected in 0.38s

## Post-build programmatic acceptance
- PASS: d74dfe73-9783-54df-8745-db25b38d49e7 (FEATURE-AutomatedTests.md)
  intent: The pytest suite is present at the application root and collects the behavior tests without executing any product code beyond import.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList/runs/20261224.215845/build/.drydock-candidates/6de60812-1f19-4c18-9b34-634b55ccbeab/cc0d4227-a56d-48b1-84e2-273d23bac842/application/.venv/bin/python
  provisioning: not requested
  return code: 0
  stdout:
    tests/test_book_entry.py::test_post_books_returns_201
    tests/test_book_entry.py::test_post_books_body_carries_submitted_title_and_author
    tests/test_book_entry.py::test_post_books_body_id_is_an_integer
    tests/test_book_entry.py::test_post_books_body_has_exactly_id_title_and_author
    tests/test_book_entry.py::test_post_books_preserves_unicode_and_internal_spacing
    tests/test_book_entry.py::test_two_posts_receive_distinct_ids
    tests/test_book_entry.py::test_posted_book_is_read_back_from_store_with_submitted_values
    tests/test_book_entry.py::test_two_posts_appear_in_store_in_insertion_order
    tests/test_book_entry.py::test_create_book_service_returns_stored_row_with_submitted_values
    tests/test_book_entry.py::test_create_book_service_row_is_listed_by_store
    tests/test_book_entry.py::test_create_app_opens_store_once_and_exposes_handle
    tests/test_book_entry.py::test_create_app_registers_post_on_books_route
    tests/test_book_entry.py::test_database_dsn_prefers_database_url_over_path
    tests/test_book_entry.py::test_database_dsn_falls_back_to_database_path
    tests/test_book_entry.py::test_database_dsn_defaults_to_data_app_db
    tests/test_book_entry.py::test_application_is_flask_instance
    tests/test_book_list.py::test_get_books_returns_200
    tests/test_book_list.py::test_get_books_body_is_a_json_array
    tests/test_book_list.py::test_get_books_items_have_exactly_id_title_and_author
    tests/test_book_list.py::test_added_book_appears_with_its_title_and_author
    tests/test_book_list.py::test_books_listed_in_the_order_they_were_added
    tests/test_book_list.py::test_full_list_is_in_ascending_id_order
    tests/test_book_list.py::test_listing_twice_returns_the_same_order
    tests/test_book_list.py::test_rejected_submission_does_not_appear_in_list
    tests/test_book_list.py::test_list_books_service_returns_rows_in_insertion_order
    tests/test_book_list.py::test_list_books_service_excludes_a_removed_book
    tests/test_book_remove.py::test_delete_existing_book_returns_204
    tests/test_book_remove.py::test_delete_existing_book_returns_empty_body
    tests/test_book_remove.py::test_deleted_book_is_absent_from_next_list_read
    tests/test_book_remove.py::test_deleted_book_is_absent_from_store
    tests/test_book_remove.py::test_delete_removes_only_the_named_book
    tests/test_book_remove.py::test_remaining_books_keep_insertion_order_after_a_removal
    tests/test_book_remove.py::test_removed_book_is_not_returned_by_a_later_list_read_after_repeat_reads
    tests/test_book_remove.py::test_repeat_delete_returns_404
    tests/test_book_remove.py::test_repeat_delete_body_has_non_empty_error_string
    tests/test_book_remove.py::test_delete_of_unknown_id_returns_404
    tests/test_book_remove.py::test_delete_of_unknown_id_body_has_error_field
    tests/test_book_remove.py::test_delete_with_non_numeric_id_returns_404_json
    tests/test_book_remove.py::test_delete_with_zero_id_returns_404
    tests/test_book_remove.py::test_delete_with_signed_id_returns_404
    tests/test_book_remove.py::test_delete_book_service_returns_removed_id
    tests/test_book_remove.py::test_delete_book_service_returns_none_for_missing_id
    tests/test_book_remove.py::test_delete_book_service_removed_row_is_not_listed
    tests/test_book_validation.py::test_empty_title_returns_400
    tests/test_book_validation.py::test_empty_title_body_has_non_empty_error_string
    tests/test_book_validation.py::test_empty_author_returns_400
    tests/test_book_validation.py::test_empty_author_body_has_non_empty_error_string
    tests/test_book_validation.py::test_whitespace_only_title_is_rejected
    tests/test_book_validation.py::test_whitespace_only_author_is_rejected
    tests/test_book_validation.py::test_missing_title_key_is_rejected
    tests/test_book_validation.py::test_missing_author_key_is_rejected
    tests/test_book_validation.py::test_non_object_body_is_rejected
    tests/test_book_validation.py::test_non_string_title_is_rejected
    tests/test_book_validation.py::test_rejected_submission_is_not_stored
    tests/test_book_validation.py::test_valid_submission_still_returns_201
    tests/test_book_validation.py::test_title_with_surrounding_spaces_is_accepted_and_stored_as_submitted
    tests/test_book_validation.py::test_validate_book_accepts_non_empty_values
    tests/test_book_validation.py::test_validate_book_reports_empty_title_reason
    tests/test_book_validation.py::test_validate_book_reports_empty_author_reason
    tests/test_book_validation.py::test_validate_book_checks_title_before_author
    tests/test_book_validation.py::test_validate_book_error_is_a_value_error
    tests/test_book_validation.py::test_create_book_service_rejects_empty_title_without_storing
    tests/test_book_validation.py::test_create_book_service_rejects_whitespace_author_without_storing
    tests/test_foundation.py::test_create_app_returns_flask_instance
    tests/test_foundation.py::test_create_app_returns_a_new_application_each_call
    tests/test_foundation.py::test_create_app_registers_only_the_book_routes
    tests/test_foundation.py::test_web_client_exposes_request_methods
    tests/test_foundation.py::test_web_client_application_has_testing_enabled
    tests/test_foundation.py::test_web_client_unknown_route_returns_404
    tests/test_foundation.py::test_check_environment_reports_no_problem_for_present_module
    tests/test_foundation.py::test_check_environment_reports_missing_module_by_name
    tests/test_foundation.py::test_require_environment_returns_false_for_missing_module
    tests/test_foundation.py::test_require_environment_returns_true_when_satisfied
    tests/test_foundation.py::test_check_environment_reports_old_python_version
    tests/test_foundation.py::test_runner_is_valid_posix_sh_syntax
    tests/test_foundation.py::test_runner_exits_nonzero_when_environment_missing
    tests/test_foundation.py::test_runner_is_present_at_application_root
    
    77 tests collected in 0.38s

## Build summary
(no summary returned)
