# TeamPulse – Evaluation and Test Results

## 1. Overview

TeamPulse was evaluated using automated unit tests and database validation tests.

The test suite contains 11 automated tests, and all 11 passed in the latest local test run.

## 2. Evaluation Cases

| ID | Evaluation case | Expected result | Status |
|---|---|---|---|
| E01 | Successful GitHub API response | Provider data is collected | Pass |
| E02 | API request timeout | Error is handled without crashing the collection process | Pass |
| E03 | Raw data storage | Original provider response is stored | Pass |
| E04 | Processed data storage | Cleaned data is stored separately | Pass |
| E05 | Admin access | Admin can view all available demo records | Pass |
| E06 | Manager access | Manager sees records within the assigned team | Pass |
| E07 | Member access | Member sees records within the assigned team | Pass |
| E08 | Invalid role | No records are returned | Pass |
| E09 | Duplicate organisation name | Database uniqueness constraint rejects duplicate | Pass |
| E10 | Duplicate user email | Database uniqueness constraint rejects duplicate | Pass |

## 3. Weak and Failure Scenarios

The following cases demonstrate how the application handles problematic inputs or conditions:

### Case 1: API Timeout
**Input:** The external API does not respond within the configured timeout.

**Expected behaviour:** The request error is handled and the collection process can continue.

**Result:** Passed using a mocked timeout in the automated test.

### Case 2: Invalid User Role
**Input:** An unsupported role is supplied to the access-control function.

**Expected behaviour:** The function should not return accessible records.

**Result:** Passed in the automated test.

### Case 3: Duplicate Database Entry
**Input:** An organisation with an existing unique name or a user with an existing email is inserted.

**Expected behaviour:** The database should reject the duplicate entry.

**Result:** Passed in the database validation tests.

## 4. Test Execution

Command used:

pytest -v


Latest local test result:

**11 passed**

## 5. Limitations of Evaluation

- Tests use mocked API responses for controlled scenarios.
- Live provider availability can change.
- No production-scale load test for 3,000 users has been performed.
- The role tests validate demo access filtering, not real identity authentication.
- Cloud deployment and persistent database behaviour should be monitored separately.

## 6. Conclusion

The automated tests validate important parts of TeamPulse, including data collection, error handling, raw and processed data storage, role-based demo filtering and database constraints.

All 11 automated tests passed in the latest local execution. Further integration, security and load testing would be required before production use.