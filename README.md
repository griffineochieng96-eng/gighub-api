# GigHub API

## Student Information

**Admission Number:** C027-01-0914/2024

## Description

GigHub API is a RESTful API built using FastAPI for managing freelance
gig listings. It allows clients and freelancers to create, view, search,
update, and delete gigs. The API also supports filtering gigs by
category and budget.

## Features

-   List all gigs
-   Filter gigs by category
-   Filter gigs by minimum and maximum budget
-   View a gig by ID
-   Search gigs by title
-   Create a new gig
-   Update a gig's budget or status
-   Delete a gig
-   Input validation using Pydantic
-   Automatic Swagger API documentation

## Technologies Used

-   Python 3
-   FastAPI
-   Uvicorn
-   Pydantic

## Installation

``` bash
pip install fastapi uvicorn
```

## Running the API

``` bash
uvicorn main:app --reload
```

Open your browser and visit:

http://127.0.0.1:8000/docs

## API Endpoints

  Method   Endpoint         Description
  -------- ---------------- --------------------------------------
  GET      /gigs            Get all gigs with optional filtering
  GET      /gigs/{gig_id}   Get a gig by ID
  GET      /gigs/search     Search gigs by title
  POST     /gigs            Create a new gig
  PUT      /gigs/{gig_id}   Update budget or status
  DELETE   /gigs/{gig_id}   Delete a gig
