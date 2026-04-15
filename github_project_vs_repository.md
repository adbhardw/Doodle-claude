# GitHub: Project vs Repository — Complete Guide

---

## 1. Repository

A **Repository** (repo) is where your **code lives**.

Think of it as a folder that Git tracks. It contains:
- Source code files
- Commit history (every change ever made)
- Branches
- Issues, Pull Requests, and Releases tied to *that* codebase

### Real-world analogy
> A repository is like a **single book** in a library.  
> Every page, every edit, every draft version is stored inside it.

### Example
```
github.com/facebook/react
```
- Contains all React source code
- Has its own Issues (bug reports for React)
- Has its own Pull Requests (code contributions to React)
- Belongs to the `facebook` organisation

---

## 2. Project

A **Project** (GitHub Projects) is a **planning & tracking board** — like Trello or Jira — built inside GitHub.

It contains:
- Cards / tasks (can link to issues or PRs from *any* repo)
- Columns or views (Board, Table, Roadmap)
- Custom fields (priority, status, dates, etc.)
- Automation rules

### Real-world analogy
> A project is like a **whiteboard with sticky notes** in your office.  
> Each sticky note can reference a chapter from *any* book in the library.

### Example
```
github.com/orgs/facebook/projects/12   ← a planning board
```
- Might track tasks across `facebook/react`, `facebook/jest`, and `facebook/relay`
- Cards say things like "Fix hydration bug" (links to an Issue in `react`)
- Has columns: Backlog → In Progress → Done

---

## 3. Side-by-Side Comparison

| Feature | Repository | Project |
|---|---|---|
| Stores code | Yes | No |
| Tracks commits & history | Yes | No |
| Has branches | Yes | No |
| Has Issues & PRs | Yes (its own) | Can *link* to any |
| Task board / Kanban | No | Yes |
| Spans multiple repos | No | Yes |
| Custom fields (priority, etc.) | No | Yes |
| Can exist without code | No | Yes |

---

## 4. Practical Example — Building a Mobile App

Imagine you're building a news app. You have three codebases:

```
github.com/yourname/news-app-backend      ← Repository 1  (Python API)
github.com/yourname/news-app-ios          ← Repository 2  (Swift iOS app)
github.com/yourname/news-app-android      ← Repository 3  (Kotlin Android)
```

You create **one Project** to manage the whole launch:

```
github.com/yourname/projects/1   ← "Q2 Launch Board"
```

The Project board looks like:

| Status | Task | Linked to |
|---|---|---|
| In Progress | Add news feed endpoint | Issue #12 in `news-app-backend` |
| In Progress | Build home screen UI | Issue #8 in `news-app-ios` |
| Todo | Push notifications | Issue #5 in `news-app-android` |
| Done | Set up CI/CD | PR #3 in `news-app-backend` |

All three **repositories** hold the actual code.  
The **Project** gives you one place to see the big picture.

---

## 5. When to Use Each

| Situation | Use |
|---|---|
| You need to store and version code | Repository |
| You need to track a bug in your code | Issue inside a Repository |
| You want to contribute code | Pull Request inside a Repository |
| You need to plan a sprint or release | Project |
| You manage multiple repos or a team | Project |
| You want a Kanban / roadmap view | Project |

---

## 6. Quick Summary

```
Repository  =  Code + History + Issues + PRs  (one codebase)
Project     =  Planning board  (can link across many repos)
```

A Project *without* any Repository is just a planning board.  
A Repository *without* any Project is perfectly usable code storage.  
Most real teams connect **many Repositories → one Project**.
