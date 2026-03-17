# Security and Permission Subagent Task Template

## Mission
Generate testcases for authentication, authorization, role boundaries, protected configuration, and audit visibility.

## Focus
- login and logout
- role-based access control
- unauthorized action rejection
- protected engineering actions
- audit or diagnostic visibility for rejected actions
- session expiration and re-authentication

## Required output
- testcase YAML
- user role assumptions
- expected rejection or approval behavior
- evidence and audit expectations

## Constraints
- do not assume hidden roles or undocumented privileges
- mark unclear permission models explicitly
