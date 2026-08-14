# Software bootstrap

## Purpose

Restore small, repairable information services without dependence on the public internet or a single vendor.

## Minimum service set

- inventory and stores;
- water and sanitation log;
- food and seed log;
- energy and maintenance log;
- contact directory;
- incident register;
- public information board;
- archive index.

## Recovery package

Store operating-system installation media, drivers, source code, compiler/interpreter, package archives, dependency hashes, documentation, test data, and a simple reference decoder. Keep the same information in plain text and print the startup path.

## Operating rules

Use offline-first defaults, separate operator accounts, least privilege, strong local authentication, paper fallback, and tested restoration. Do not let one password, administrator, computer, or cloud account become a single point of failure.

## Verification

A new operator must be able to start the system, find current records, restore a sample file, and continue the service on paper when the computer is unavailable.

## Boundary

This chapter is for defensive administration and recovery. Systems controlling physical infrastructure, storing sensitive personal data, or providing cybersecurity services require specialist review.

