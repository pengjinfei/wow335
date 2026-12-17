"""Run from wow335. Replay the server's smooth ground path using this host's Detour and mmaps."""
from pathlib import Path
import subprocess as sp, tempfile, sys
a=Path('azerothcore-wotlk')
p=a/'src/server/game/Movement/MovementGenerators/PathGenerator.cpp'
src=p.read_text()
def body(name):
    i=src.index('PathGenerator::'+name+'(')
    return src[src.rfind('\n',0,i)+1:src.index('\n}',i)+2].replace('PathGenerator::','').replace(') const\n',')\n')
cpp=r'''
#include "DetourNavMeshQuery.h"
#include "DetourCommon.h"
#include <cmath>
#include <cstdio>
#include <cstring>
#include <cassert>
#include <fstream>
#include <filesystem>
#include <iostream>
using uint32=unsigned;
using int32=int;
using namespace std;
constexpr int MAX_PATH_LENGTH=512,MAX_POINT_PATH_LENGTH=512,VERTEX_SIZE=3,INVALID_POLYREF=0;
constexpr float SMOOTH_PATH_STEP_SIZE=4.f, SMOOTH_PATH_SLOP=.3f;
dtNavMesh* _navMesh=dtAllocNavMesh();
dtNavMeshQuery* _navMeshQuery=dtAllocNavMeshQuery();
dtQueryFilter _filter;
constexpr bool _slopeCheck=false;
constexpr int PATHFIND_NORMAL=1;
int _type;
#define LOG_DEBUG(...) ((void)0)
'''
smooth=body('FindSmoothPath')
# Only replay ground movement without slope checks.
smooth=smooth[:smooth.index('bool canCheckSlope')]+smooth[smooth.index('// Handle end of path'):]
cpp+='\n'.join([body('InRangeYZX'),body('FixupCorridor'),body('GetSteerTarget'),smooth])
cpp+=r'''
int main(){
 dtNavMeshParams m;
 string dir="data/world/mmaps/";
 ifstream(dir+"602.mmap",ios::binary).read((char*)&m,sizeof m);
 assert(dtStatusSucceed(_navMesh->init(&m)));
 for(auto& e:filesystem::directory_iterator(dir)){
   if(e.path().extension()!=".mmtile" || e.path().filename().string().substr(0,3)!="602")continue;
   ifstream f(e.path(),ios::binary);
   int h[4];f.read((char*)h,sizeof h);assert(h[0]==0x4d4d4150);
   f.seekg(-h[3],ios::end);
   auto data=(unsigned char*)dtAlloc(h[3],DT_ALLOC_PERM);
   assert(f.read((char*)data,h[3]));
   assert(dtStatusSucceed(_navMesh->addTile(data,h[3],DT_TILE_FREE_DATA,0,nullptr)));
 }
 assert(dtStatusSucceed(_navMeshQuery->init(_navMesh,2048)));
 float s[3],t[3],ext[]={3,5,3},c[3],pts[512*3];
 while(cin>>s[2]>>s[0]>>s[1]>>t[2]>>t[0]>>t[1]){
  dtPolyRef u=0,v=0,poly[512];int n=0,count=0;
  _navMeshQuery->findNearestPoly(s,ext,&_filter,&u,c);
  _navMeshQuery->findNearestPoly(t,ext,&_filter,&v,c);
  assert(u && v);
  auto r=_navMeshQuery->findPath(u,v,s,t,&_filter,poly,&n,512);
  assert(dtStatusSucceed(r)&&n>0);
  _type=poly[n-1]==v ? PATHFIND_NORMAL : 0;
  auto ok=FindSmoothPath(s,t,poly,n,pts,&count,512);
  printf("%.3f %.3f -> %.3f %.3f %s polys=%d steps=%d",s[2],s[0],t[2],t[0],dtStatusSucceed(ok)&&poly[n-1]==v?"ok":"fail",n,count);
  for(int i=0;i<count&&i<12;i++)printf(" %.4f,%.4f",pts[3*i+2],pts[3*i]);
  puts("");
 }
}
'''
with tempfile.TemporaryDirectory() as d:
    exe=d+'/nav'
    sp.run(['clang++','-std=c++20','-I'+str(a/'deps/recastnavigation/Detour/Include'),'-x','c++','-','-x','none',a/'var/build/obj/deps/recastnavigation/Detour/libDetour.a','-o',exe],input=cpp,text=True,check=True)
    sp.run([exe],check=True)
