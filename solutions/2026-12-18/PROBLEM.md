# Problem: How to add images to models (tables) and save it to database in FastAPI framework?

**Date:** 2026-12-18

**Source:** Stack Overflow

**Category:** data

**Why Selected:** Trending problem in data category

## Description

I deal with FastAPI and can't figure out how to make simple (from the point of view of my experience with django) thing - add a product with an image to the database. As I understood it, the image should be stored in a static folder and only a link to it should be stored in the database. Based on the information from the official documentation, I have added this scheme schema.py from pydantic import BaseModel, HttpUrl from typing import Optional class ProductImageSchema(BaseModel): url: HttpUrl 

## Original URL

https://stackoverflow.com/questions/63017929/how-to-add-images-to-models-tables-and-save-it-to-database-in-fastapi-framewor
