// Offline path query on .mmtile files with the server's own Detour: does a path exist between two world points?
// usage: navpath <mmaps dir> <map> <tile file,...>  x y z  x y z
// Prints the polygon path status and the straight path corners (flag 4 = off-mesh connection start).
#include "DetourNavMesh.h"
#include "DetourNavMeshQuery.h"
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <string>
#include <vector>

static std::vector<unsigned char> slurp(std::string const& path)
{
    std::vector<unsigned char> out;
    if (FILE* f = fopen(path.c_str(), "rb"))
    {
        fseek(f, 0, SEEK_END);
        out.resize(ftell(f));
        fseek(f, 0, SEEK_SET);
        if (fread(out.data(), 1, out.size(), f) != out.size())
            out.clear();
        fclose(f);
    }
    return out;
}

int main(int argc, char** argv)
{
    if (argc != 10)
        return printf("usage: navpath <mmaps dir> <map> <tile,...> x y z x y z\n"), 2;
    std::string dir = argv[1];
    char name[64];
    snprintf(name, sizeof(name), "/%03d.mmap", atoi(argv[2]));
    std::vector<unsigned char> params = slurp(dir + name);
    if (params.size() != sizeof(dtNavMeshParams))
        return printf("bad .mmap\n"), 1;
    dtNavMesh* mesh = dtAllocNavMesh();
    if (dtStatusFailed(mesh->init(reinterpret_cast<dtNavMeshParams*>(params.data()))))
        return printf("init failed\n"), 1;
    static std::vector<std::vector<unsigned char>> keep;
    for (char* tile = strtok(argv[3], ","); tile; tile = strtok(nullptr, ","))
    {
        keep.push_back(slurp(tile));
        std::vector<unsigned char>& data = keep.back();
        if (data.size() <= 56 || dtStatusFailed(mesh->addTile(data.data() + 56, int(data.size()) - 56, 0, 0, nullptr)))
            return printf("addTile failed: %s\n", tile), 1;
    }
    dtNavMeshQuery* query = dtAllocNavMeshQuery();
    query->init(mesh, 4096);
    dtQueryFilter filter;
    // PathGenerator::CreateFilter for a bot (headless session), the strictest of the three: ground | water,
    // without magma | slime | steep ground; creatures and real players exclude nothing
    filter.setIncludeFlags(0x01 | 0x08);
    filter.setExcludeFlags(0x02 | 0x04 | 0x10);
    filter.setAreaCost(0x08, 5.0f);
    float a[3] = { float(atof(argv[5])), float(atof(argv[6])), float(atof(argv[4])) };  // Detour (y, z, x)
    float b[3] = { float(atof(argv[8])), float(atof(argv[9])), float(atof(argv[7])) };
    float ext[3] = { 3.0f, 5.0f, 3.0f }, na[3], nb[3];
    dtPolyRef pa = 0, pb = 0;
    query->findNearestPoly(a, ext, &filter, &pa, na);
    query->findNearestPoly(b, ext, &filter, &pb, nb);
    if (!pa || !pb)
        return printf("no polygon at %s\n", pa ? "end" : "start"), 1;
    dtPolyRef path[512];
    int n = 0;
    dtStatus st = query->findPath(pa, pb, na, nb, &filter, path, &n, 512);
    bool complete = n > 0 && path[n - 1] == pb && !dtStatusDetail(st, DT_PARTIAL_RESULT);
    float corners[64 * 3];
    unsigned char flags[64];
    dtPolyRef refs[64];
    int m = 0;
    query->findStraightPath(na, nb, path, n, corners, flags, refs, &m, 64, DT_STRAIGHTPATH_ALL_CROSSINGS * 0);
    printf("%s polys=%d corners=%d:", complete ? "COMPLETE" : "PARTIAL", n, m);
    for (int i = 0; i < m; ++i)
        printf(" (%.1f,%.1f,%.1f)%s", corners[i * 3 + 2], corners[i * 3], corners[i * 3 + 1], flags[i] & 4 ? "*" : "");
    printf("\n");
    return complete ? 0 : 3;
}
