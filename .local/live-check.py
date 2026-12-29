import httpx, time
from pathlib import Path
base = Path('.local')
with httpx.Client(base_url="http://127.0.0.1:8000",trust_env=False) as c:
    for i in range(30):
        try:
            if c.get('/ready').status_code==200:break
        except httpx.ConnectError: pass
        time.sleep(1)
    else: raise SystemExit("Readiness failed")
    for row in (base/'demo-accounts').read_text().splitlines():
        role, email=row.split()
        r=c.post('/auth/login',json=dict(email=email,password=(base/'demo-password').read_text().strip()))
        assert r.status_code==200
        h={'Authorization':'Bearer '+r.json()['access_token']}
        roles={'teacher':['/attendance/teacher/courses'], 'student':['/dashboard/student','/intelligence/attendance/risk','/courses/','/scholarships/','/notifications/','/documents/my'], 'admin':['/admin/stats','/admin/students','/intelligence/admin/overview']}
        for url in ['/auth/me',*roles[role]]:
            result=c.get(url,headers=h)
            print(role,url,result.status_code)
            assert result.status_code==200
