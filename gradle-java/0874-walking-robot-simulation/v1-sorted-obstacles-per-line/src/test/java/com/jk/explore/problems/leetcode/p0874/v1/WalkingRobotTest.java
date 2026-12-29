package com.jk.explore.problems.leetcode.p0874.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class WalkingRobotTest {

    private final WalkingRobot solution = new WalkingRobot();

    @Test
    void examples() {
        assertEquals(25, solution.robotSim(new int[]{4, -1, 3}, new int[][]{}));
        assertEquals(65, solution.robotSim(new int[]{4, -1, 4, -2, 4}, new int[][]{{2, 4}}));
        assertEquals(36, solution.robotSim(new int[]{6, -1, -1, 6}, new int[][]{{0, 0}}));
    }
}
