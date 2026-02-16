# Requirements
```bash
# virtual environment
python -m venv .venv
source .venv/bin/activate

# updating pip, wheel and setuptools
python -m pip install -U pip wheel setuptools

# requirements
pip install streamlit
pip install openai
pip install pymongo
pip install python-dotenv
```

# Files
- [database.py](./database.py) file has the functions to fetch profiles from the vectorstore. MongoDB Atlas is being used.
- [llm.py](./llm.py) file has the functions to ask LLM for filters to be used in the vectorstore query, as well as the functions to create embeddings.
- [app.py](./app.py) file has the streamlit logic.

# How to run?
```bash
python -m streamlit run app.py
```

# schema Used in Profiles
> **__Note:__** Following example is the JSON for how data is in the vectorstore.
```json
/** 
* Paste one or more documents here
*/
{
  "embedding_type": "experience",
  "embedding": [ 1536 dimension ],
  "metadata": {
    "email": "Jack@Doe.co",
    "name": "JAck Doe",
    "location": "United Kingdom",
    "years_of_experience": "2",
    "languages": "Spanish (Native or bilingual); English (Native or bilingual)",
    "preferred_working_hours": "Mon–Sun: 08:00–20:00 BST",
    "ways_of_working": "Online: Yes; In-person: Yes; Remote only: No",
    "permanent_employment": "May Be; Open to discussing permanent employment",
    "registration_date": "2025-04-30 00:00:00",
    "reviews": "No reviews yet",
    "has_endorsements": true,
    "has_reviews": false,

    "about_me": "",
    "areas_of_expertise": "",
    "therapy_areas": "",
    "projects": "",
    "education": "",
    "experience": "",
    "endorsements": ""
  }
}
```
> **__Note:__** The Embeddings are made for each key starting from about_me to endorsements