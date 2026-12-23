
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from random import choice

app = FastAPI(
    title="⚖️ Суд над котами",
    description="Верховный мяукающий суд. Здесь ни один кот не останется безнаказанным!",
    version="1.0"
)

cases = []
next_id = 1

from fastapi.responses import FileResponse

@app.get("/web")
def web():
    return FileResponse("index.html")



class CatCase(BaseModel):
    cat_name: str
    crime: str
    evidence: list[str] = []


@app.get("/")
def home():
    return {
        "message": "Добро пожаловать в Суд над котами!",
        "status": "Суд работает",
        "motto": "Каждый кот имеет право на адвоката... но не на тунец."
    }


@app.post("/cases")
def create_case(data: CatCase):
    global next_id

    case = {
        "id": next_id,
        "cat_name": data.cat_name,
        "crime": data.crime,
        "evidence": data.evidence,
        "verdict": "Ожидает суда",
        "punishment": None
    }

    cases.append(case)
    next_id += 1

    return {
        "message": "Судебное дело создано!",
        "case": case
    }


@app.get("/cases")
def get_cases():
    return {
        "total": len(cases),
        "cases": cases
    }


@app.get("/cases/{case_id}")
def get_case(case_id: int):
    for case in cases:
        if case["id"] == case_id:
            return case

    raise HTTPException(
        status_code=404,
        detail="Судебное дело не найдено"
    )


@app.post("/cases/{case_id}/verdict")
def give_verdict(case_id: int):
    for case in cases:
        if case["id"] == case_id:

            verdict = choice(["ВИНОВЕН", "ОПРАВДАН"])

            punishments = [
                "3 дня без тунца",
                "14 часов сна под наблюдением хозяина",
                "Обязательная уборка шерсти",
                "Пожизненное заключение в коробке",
                "Запрет на сбрасывание кружек"
            ]

            case["verdict"] = verdict

            if verdict == "ВИНОВЕН":
                case["punishment"] = choice(punishments)
            else:
                case["punishment"] = (
                    "Полное оправдание. Выдать коту вкусняшку."
                )

            return {
                "court": "Верховный мяукающий суд",
                "case_id": case_id,
                "cat": case["cat_name"],
                "crime": case["crime"],
                "verdict": verdict,
                "punishment": case["punishment"]
            }

    raise HTTPException(
        status_code=404,
        detail="Судебное дело не найдено"
    )


@app.delete("/cases/{case_id}")
def delete_case(case_id: int):
    for case in cases:
        if case["id"] == case_id:
            cases.remove(case)
            return {"message": "Дело закрыто и удалено!"}

    raise HTTPException(
        status_code=404,
        detail="Судебное дело не найдено"
    )
