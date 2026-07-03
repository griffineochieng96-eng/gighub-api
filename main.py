from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Optional, Literal

app = FastAPI(
    title="GigHub API",
    description="API for managing freelance gigs in Nairobi",
    version="1.0.0"
)

# Allowed categories and statuses
ALLOWED_CATEGORIES = ["Development", "Design", "Writing"]
ALLOWED_STATUSES = ["Open", "In Progress", "Closed"]

# In-memory database
gigs_db = [
    {
        "id": 1,
        "title": "Build a React Dashboard",
        "description": "Build a responsive React dashboard for a fintech startup with authentication and charts.",
        "category": "Development",
        "budget": 25000.0,
        "currency": "KES",
        "status": "Open",
        "client_name": "Jane Muthoni"
    },
    {
        "id": 2,
        "title": "Design Company Logo",
        "description": "Create a modern logo and branding package for a newly established technology company.",
        "category": "Design",
        "budget": 12000.0,
        "currency": "KES",
        "status": "Open",
        "client_name": "Brian Otieno"
    },
    {
        "id": 3,
        "title": "Write Blog Articles",
        "description": "Write five engaging SEO-friendly blog articles on digital marketing and entrepreneurship.",
        "category": "Writing",
        "budget": 8000.0,
        "currency": "KES",
        "status": "In Progress",
        "client_name": "Mercy Wanjiku"
    },
    {
        "id": 4,
        "title": "Develop Mobile App",
        "description": "Develop an Android application for food delivery with payment integration and GPS tracking.",
        "category": "Development",
        "budget": 50000.0,
        "currency": "KES",
        "status": "Open",
        "client_name": "David Mwangi"
    },
    {
        "id": 5,
        "title": "Design Event Poster",
        "description": "Design an attractive promotional poster for a university innovation and technology event.",
        "category": "Design",
        "budget": 6000.0,
        "currency": "KES",
        "status": "Closed",
        "client_name": "Faith Achieng"
    },
    {
        "id": 6,
        "title": "Technical Documentation",
        "description": "Prepare clear and detailed software documentation for an inventory management system.",
        "category": "Writing",
        "budget": 10000.0,
        "currency": "KES",
        "status": "Open",
        "client_name": "Kevin Kiptoo"
    },
    {
        "id": 7,
        "title": "Portfolio Website",
        "description": "Create a professional portfolio website for a software engineer using modern web technologies.",
        "category": "Development",
        "budget": 18000.0,
        "currency": "KES",
        "status": "In Progress",
        "client_name": "Esther Njeri"
    },
    {
        "id": 8,
        "title": "Social Media Graphics",
        "description": "Design creative graphics for a one-month social media marketing campaign across platforms.",
        "category": "Design",
        "budget": 9000.0,
        "currency": "KES",
        "status": "Open",
        "client_name": "Samuel Kariuki"
    },
    {
        "id": 9,
        "title": "Business Proposal Writing",
        "description": "Write a professional business proposal for a startup seeking investment funding opportunities.",
        "category": "Writing",
        "budget": 15000.0,
        "currency": "KES",
        "status": "Open",
        "client_name": "Lucy Atieno"
    }
]

# Pydantic model for creating a new gig
class GigCreate(BaseModel):
    title: str = Field(..., min_length=5, max_length=100)
    description: str = Field(..., min_length=20, max_length=500)
    category: Literal["Development", "Design", "Writing"]
    budget: float = Field(..., gt=0)
    client_name: str = Field(..., min_length=2, max_length=50)

# Pydantic model for updating an existing gig
class GigUpdate(BaseModel):
    budget: Optional[float] = Field(None, gt=0)
    status: Optional[Literal["Open", "In Progress", "Closed"]] = None
  # ==========================================
# GET ALL GIGS (WITH OPTIONAL FILTERING)
# ==========================================
@app.get("/gigs")
def get_gigs(
    category: Optional[str] = None,
    min_budget: Optional[float] = None,
    max_budget: Optional[float] = None
):
    results = gigs_db

    if category:
        results = [
            gig for gig in results
            if gig["category"].lower() == category.lower()
        ]

    if min_budget is not None:
        results = [
            gig for gig in results
            if gig["budget"] >= min_budget
        ]

    if max_budget is not None:
        results = [
            gig for gig in results
            if gig["budget"] <= max_budget
        ]

    return results


# ==========================================
# GET GIG BY ID
# ==========================================
@app.get("/gigs/{gig_id}")
def get_gig(gig_id: int):

    for gig in gigs_db:
        if gig["id"] == gig_id:
            return gig

    raise HTTPException(
        status_code=404,
        detail="Gig not found"
    )


# ==========================================
# SEARCH GIGS
# ==========================================
@app.get("/gigs/search")
def search_gigs(q: str):

    results = []

    for gig in gigs_db:
        if q.lower() in gig["title"].lower():
            results.append(gig)

    return results


# ==========================================
# CREATE NEW GIG
# ==========================================
@app.post("/gigs")
def create_gig(gig: GigCreate):

    # Check duplicate title
    for existing_gig in gigs_db:
        if existing_gig["title"].lower() == gig.title.lower():
            raise HTTPException(
                status_code=400,
                detail="Gig already exists"
            )

    # Generate new ID
    new_id = max([g["id"] for g in gigs_db]) + 1 if gigs_db else 1

    new_gig = {
        "id": new_id,
        "title": gig.title,
        "description": gig.description,
        "category": gig.category,
        "budget": gig.budget,
        "currency": "KES",
        "status": "Open",
        "client_name": gig.client_name
    }

    gigs_db.append(new_gig)

    return {
        "message": "Gig created successfully",
        "gig": new_gig
    }


# ==========================================
# UPDATE GIG
# ==========================================
@app.put("/gigs/{gig_id}")
def update_gig(
    gig_id: int,
    gig_update: GigUpdate
):

    for index, gig in enumerate(gigs_db):

        if gig["id"] == gig_id:

            if gig_update.budget is not None:
                gigs_db[index]["budget"] = gig_update.budget

            if gig_update.status is not None:
                gigs_db[index]["status"] = gig_update.status

            return {
                "message": "Gig updated successfully",
                "gig": gigs_db[index]
            }

    raise HTTPException(
        status_code=404,
        detail="Gig not found"
    )


# ==========================================
# DELETE GIG
# ==========================================
@app.delete("/gigs/{gig_id}")
def delete_gig(gig_id: int):

    for index, gig in enumerate(gigs_db):

        if gig["id"] == gig_id:

            deleted_gig = gigs_db.pop(index)

            return {
                "message": "Gig deleted successfully",
                "gig": deleted_gig
            }

    raise HTTPException(
        status_code=404,
        detail="Gig not found"
    ) 