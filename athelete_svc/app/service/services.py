from app.domain.models import Athlete

class AthleteService():

    def __init__(self,repo):
        self.repo = repo

    def create(self,data):
        ath = Athlete(**data,id=0)
        id = self.repo.save(ath)
        ath.id = id
        return ath
    
    def get(self,id):
        athlete = self.repo.get(id)
        if not athlete:
            return None
        else:
            return Athlete(**athlete)
        
    def delete(self,id):
        try :
            self.repo.remove(id)
            return 0
        except:
            raise Exception("Could not remove from database")
        
    def find(self,key,value):
        athletes = self.repo.find(key,value)
        athlete_list = []
        for athlete in athletes:
            athlete_list.append(Athlete(**athlete))
        return athlete_list

    
