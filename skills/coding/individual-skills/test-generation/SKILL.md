---
name: test-generation
description: Authoring comprehensive, robust, and maintainable unit, integration, and end-to-end tests across Vitest, Jest, Pytest, Go test, and Playwright. Covers happy paths, boundary conditions, and mock strategies.
---

# Test Generation Skill

## Purpose
Author high-quality, resilient, and meaningful automated tests. Enforces high branch and statement coverage on business-critical logic, realistic boundary condition testing, and clean isolation without brittle over-mocking.

## Activation Triggers
- Writing tests for newly implemented features, bug fixes, or refactored modules.
- User requests: "write tests for X", "generate unit tests", "create integration test suite", "add test coverage for Y".
- Improving repository test coverage and regression protection.

## Step-by-Step Procedure

1. **Test Scope & Framework Identification**:
   - Detect project test framework (`vitest`, `jest`, `playwright`, `cypress`, `pytest`, `cargo test`, `dart test`).
   - Identify test level:
     - **Unit Test**: Tests pure functions, utility methods, and domain logic in complete isolation.
     - **Integration Test**: Tests interactions between multiple units (e.g. Service + Database Repository + Controller).
     - **E2E Test**: Tests complete user flows in real or simulated browser environments.

2. **Test Case Matrix Formulation (Triple-A Pattern)**:
   - Structure every test with **Arrange, Act, Assert**:
     - **Arrange**: Set up prerequisites, mock inputs, and dependencies.
     - **Act**: Execute the single function or action under test.
     - **Assert**: Verify expected outcome, state mutation, or thrown exception.
   - Design test matrix:
     - **Happy Path**: Standard expected inputs with expected outputs.
     - **Boundary Conditions**: Empty collections, zero values, maximum lengths, unicode characters, off-by-one limits.
     - **Error & Exception Paths**: Invalid schemas, unauthorized access, missing records, network timeouts.
     - **Asynchronous & Race Conditions**: Unresolved promises, concurrent mutations, debounce/throttle timers.

3. **Mocking & Isolation Strategy**:
   - Favor testing against real in-memory dependencies (e.g. SQLite, test databases) over excessive mocking.
   - Mock only external boundaries (third-party payment gateways, external HTTP APIs, email dispatchers).
   - Never mock the system under test.
   - Clear and reset mocks between tests (`afterEach(() => { vi.clearAllMocks(); })`) to prevent test pollution.

4. **Writing Idiomatic Assertions**:
   - Assert observable behavior and state, not private implementation details.
   - Use precise matchers:
     - Check exact values: `expect(result.status).toBe('active')`.
     - Check errors: `await expect(fn()).rejects.toThrow(NotFoundError)`.
     - Check call counts and arguments on mocked third parties: `expect(paymentGateway.charge).toHaveBeenCalledWith(expectedPayload)`.

5. **Test Execution & Coverage Measurement**:
   - Run tests using the project's test runner: `npm test`, `npx vitest run path/to/test.spec.ts`.
   - Measure coverage on modified files: `npm test -- --coverage`.
   - Ensure all assertions pass deterministically with zero intermittent/flaky behavior.

## Required Checks
- [ ] Tests pass deterministically across repeated runs.
- [ ] Tests fail when intentional bugs are introduced in the implementation.
- [ ] Mocks are cleanly reset after each test run.
- [ ] Test names describe behavior clearly (`it('should throw UnauthorizedError when token is expired')`).

## Expected Output
- High-quality test file located in idiomatic test directory (`tests/`, `__tests__/`, or co-located `.spec.ts`).
- Clean test execution logs showing 100% passing tests.
- Coverage summary report for the target module.

## Common Failure Cases
- Tautological testing: mocking both the inputs and return values so the test merely asserts the mock itself.
- Tests depending on execution order: state leaking from one test into the next.
- Testing private implementation details that break on minor refactoring without any change in behavior.

## Security Considerations
- Never use live production API keys or customer data in test fixtures.
- Ensure test teardown scripts drop test databases and temporary credentials cleanly.
