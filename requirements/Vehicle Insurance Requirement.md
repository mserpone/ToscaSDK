# Enter Vehicle Data – Automobile Insurance Quote

**Issue Type:** Story

## Summary

Enter Vehicle Data – Automobile Insurance Quote for https://sampleapp.tricentis.com/101/app.php

## Description

As a customer requesting an automobile insurance quote,
I want to enter my vehicle details in a guided form,
So that the system can calculate and present accurate insurance options.

## Business Context

- This is the first step of a 5-step quote process.
- Users must complete all mandatory vehicle fields before proceeding.
- Validation and guidance are required to prevent incorrect or incomplete submissions.

## Acceptance Criteria

**AC1 – Page Load & Step Indicator**
Given the user navigates to Automobile Insurance
When the Enter Vehicle Data page loads
Then the correct step is highlighted and breadcrumb is displayed.

**AC2 – Required Fields Are Clearly Indicated**
All mandatory fields are marked with an asterisk.

**AC3 – Vehicle Make Validation**
Make must be selected from the dropdown before proceeding.

**AC4 – Engine Performance Validation**
Only numeric values are accepted and field is mandatory.

**AC5 – Date of Manufacture Validation**
Date must be valid, correctly formatted, and not in the future.

**AC6 – Dropdown Validation**
Default selections are not accepted for mandatory dropdowns.

**AC7 – List Price Validation**
Only numeric values greater than zero are accepted.

**AC8 – License Plate Number Optional**
Field is optional and does not block navigation.

**AC9 – Annual Mileage Validation**
Only numeric values greater than zero are accepted.

**AC10 – Next Button Behavior**
Navigation proceeds only when all mandatory fields are valid.

## Out of Scope

- Quote calculation logic
- Pricing rules
- Backend integrations

## Definition of Done

- All acceptance criteria met
- Validation implemented
- QA tests passed
- No critical or high defects
