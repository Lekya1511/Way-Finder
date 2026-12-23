import os,sys,tempfile
sys.path.insert(0,os.path.dirname(os.path.dirname(__file__)))
os.environ["DB_ENGINE"]="sqlite"
os.environ["DATABASE"]=os.path.join(tempfile.mkdtemp(),"t.db")
import engine,app as A
c=A.app.test_client()
def test_haversine(): assert 330<engine.haversine((51.5,-0.12),(48.85,2.35))<350
def test_2opt_not_worse():
    p=[(0,0),(0,3),(0,1),(0,2),(0,4)]; o=engine.optimize_route(p)
    assert engine.route_length(o,p)<=engine.route_length(list(range(5)),p)+1e-9 and sorted(o)==[0,1,2,3,4]
def test_recommend_ranks_interest():
    r=c.post("/api/recommend",json={"interests":["beaches","nature"],"budget_per_day":100}).get_json()
    assert r[0]["name"].startswith("Ubud")
def test_recommend_invalid(): assert c.post("/api/recommend",json={"budget_per_day":-1}).status_code==400
def test_itinerary_varies_by_input():
    a=c.post("/api/itinerary",json={"destination_id":1,"days":2,"interests":["food"]}).get_json()
    b=c.post("/api/itinerary",json={"destination_id":1,"days":3,"interests":["heritage"]}).get_json()
    assert len(a["days"])==2 and len(b["days"])==3 and a["days"]!=b["days"]
    assert all(s["slot"] in engine.SLOTS for d in a["days"] for s in d["slots"])
def test_auth_and_trips():
    t=c.post("/api/register",json={"name":"A","email":"a@b.co","password":"secret1"}).get_json()["token"]
    h={"Authorization":"Bearer "+t}
    assert c.get("/api/trips").status_code==401
    assert c.post("/api/trips",json={"title":"x","payload":{"a":1}},headers=h).status_code==201
    assert len(c.get("/api/trips",headers=h).get_json())==1
