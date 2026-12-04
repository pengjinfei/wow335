// Actual MotionMaster method, with a capturing generator double at the constructor boundary.
#include <cassert>
#include <cstdint>
#include <memory>
#include <optional>
#include <vector>
#include "G3D/Vector3.h"
using uint32 = uint32_t;
namespace Movement { using PointsArray = std::vector<G3D::Vector3>; }
enum ForcedMovement { FORCED_MOVEMENT_NONE };
enum MovementSlot { MOTION_SLOT_ACTIVE };
enum class AnimTier { Ground };
constexpr uint32 UNIT_FLAG_DISABLE_MOVE = 1;
#define LOG_DEBUG(...) ((void)0)
struct Unit
{
    bool player = true, disabled = false;
    bool IsPlayer() const { return player; }
    bool HasUnitFlag(uint32) const { return disabled; }
};
struct Player : Unit {};
struct Creature : Unit {};
struct MovementGenerator
{
    Movement::PointsArray points;
    bool hasPath = false, generated = false, forced = false;
    virtual ~MovementGenerator() = default;
};
template <typename T> struct PointMovementGenerator : MovementGenerator
{
    PointMovementGenerator(uint32, float, float, float, ForcedMovement, float, float,
                           Movement::PointsArray const* path, bool generate, bool force, std::optional<AnimTier>)
    {
        hasPath = path != nullptr;
        if (path) points = *path;
        generated = generate;
        forced = force;
    }
};
struct MotionMaster
{
    Unit* _owner;
    std::unique_ptr<MovementGenerator> current;
    explicit MotionMaster(Unit* owner) : _owner(owner) {}
    void Mutate(MovementGenerator* generator, MovementSlot) { current.reset(generator); }
    // INJECT_POINT_DECLARATION
};

// INJECT_POINT_METHOD

int main()
{
    Unit owner;
    MotionMaster motion(&owner);
    motion.MovePoint(0, 1, 2, 3);
    assert(!motion.current->hasPath && motion.current->generated && motion.current->forced);
    Movement::PointsArray path{{0,0,0},{5,0,0},{10,0,0}};
    motion.MovePoint(0, 10, 0, 0, FORCED_MOVEMENT_NONE, 0, 0, false, false,
                     MOTION_SLOT_ACTIVE, std::nullopt, &path);
    assert(motion.current->hasPath && !motion.current->generated && !motion.current->forced);
    assert(motion.current->points.size() == 3 && motion.current->points.back().x == 10);
    owner.player = false;
    motion.MovePoint(0, 10, 0, 0, FORCED_MOVEMENT_NONE, 0, 0, false, false,
                     MOTION_SLOT_ACTIVE, std::nullopt, &path);
    assert(motion.current->hasPath && motion.current->points.size() == 3);
    owner.disabled = true;
    MovementGenerator* previous = motion.current.get();
    motion.MovePoint(0, 1, 2, 3);
    assert(motion.current.get() == previous);
}
