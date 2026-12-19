# TeamPulse – Evaluation and Test Results

## 1. Automated Testing

The project currently has 11 automated tests. The latest local execution reported 11 passed.

Command:
```bash
pytest -v
```

Tests cover API handling, timeout handling, raw and processed data storage, demo role filtering and database validation.

## 2. Evaluation Cases

| ID | Evaluation case | Expected result | Actual result |
|---|---|---|---|
| E01 | Successful mocked GitHub response | Data is collected | Pass |
| E02 | API timeout | Error is handled | Pass |
| E03 | Raw response storage | Original response is stored | Pass |
| E04 | Processed data storage | Cleaned record is stored separately | Pass |
| E05 | Admin role | All available demo records are visible | Pass |
| E06 | Manager role | Assigned team records are visible | Pass |
| E07 | Member role | Assigned team records are visible | Pass |
| E08 | Invalid role | No records are returned | Pass |
| E09 | Duplicate organisation name | Database rejects duplicate | Pass |
| E10 | Duplicate user email | Database rejects duplicate | Pass |

## 3. Weak and Failure Cases

### E11 – External API unavailable
**Expected:** The provider failure should be handled without crashing other collection operations.

**Actual:** Timeout handling is covered using a mocked test. Live provider outages have not been comprehensively tested.

**Limitation:** Provider availability and response formats can change.

### E12 – Unauthenticated access
**Expected:** Only authenticated users should access protected information.

**Actual:** Integrated sign-in is not implemented. The application uses a demonstration role selector.

**Limitation:** This is not production-secure authentication.

### E13 – High concurrent user load
**Expected:** The application should remain responsive under the expected workload.

**Actual:** No load test for 3,000 concurrent users has been performed.

**Limitation:** The current SQLite and Azure F1 configuration is a prototype.

## 4. Evaluation Summary

The 11 automated tests passed in the latest local run. The additional weak and failure scenarios document known limitations rather than claiming that unimplemented capabilities have passed testing.

Further live integration, security, persistence and load testing are required before production deployment.