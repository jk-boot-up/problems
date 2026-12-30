package com.jk.explore.problems.leetcode.p2751.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.List;

import static org.junit.jupiter.api.Assertions.*;

class RobotCollisionsTest {

    private final RobotCollisions solution = new RobotCollisions();

    @Test
    void examples() {
        assertEquals(List.of(2, 17, 9, 15, 10), solution.survivedRobotsHealths(new int[]{5, 4, 3, 2, 1}, new int[]{2, 17, 9, 15, 10}, "RRRRR"));
        assertEquals(List.of(14), solution.survivedRobotsHealths(new int[]{3, 5, 2, 6}, new int[]{10, 10, 15, 12}, "RLRL"));
        assertEquals(List.of(), solution.survivedRobotsHealths(new int[]{1, 2, 5, 6}, new int[]{10, 10, 11, 11}, "RLRL"));
        assertEquals(List.of(3), solution.survivedRobotsHealths(new int[]{1, 2, 3}, new int[]{1, 2, 5}, "RRL"));
    }
}
