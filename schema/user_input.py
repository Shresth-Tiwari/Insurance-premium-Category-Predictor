
from pydantic import BaseModel , Field,computed_field,field_validator
from typing import Literal,Annotated
from config.city_tier import tier_1_cities,tier_2_cities


class client(BaseModel):
    age:Annotated[int,Field(...,ge=0,le=100,description="age of the person")]
    weight:Annotated[int,Field(...,ge=0,le=200,description="weight of the person")]
    height:Annotated[float,Field(...,ge=0,le=3,description="height of the person")]
    income_lpa:Annotated[int,Field(...,ge=0,description="income of the person")]
    smoker:Annotated[bool,Field(...,ge=0,description="income of the person")]
    city:Annotated[str,Field(...,description="city")]
    occupation:Annotated[Literal[       'retired',     'freelancer',        'student', 'government_job',
 'business_owner',     'unemployed',    'private_job'],Field(...,description="occupation")]

    @field_validator('city')
    @classmethod
    def normalize_city(vls,v:str)-> str:
        v=v.strip().title()
        return v

    @computed_field
    @property
    def bmi(self) -> float:
        return self.weight/self.height**2

    @computed_field
    @property
    def age_group(self)-> Literal['young','adult','middle_aged','senior']:
        if self.age < 25:
            return "young"
        elif self.age < 45:
            return "adult"
        elif self.age < 60:
            return "middle_aged"
        return "senior"

    @computed_field
    @property
    def lifestyle_risk(self) ->Literal['high','medium','low']:
        if self.smoker and self.bmi > 30:
            return "high"
        elif self.smoker or self.bmi > 27:
            return "medium"
        else:
            return "low"

    @computed_field
    @property
    def city_tier(self) -> Literal[1,2,3]:
        if self.city in tier_1_cities:
            return 1
        elif self.city in tier_2_cities:
            return 2
        else:
            return 3