package com.jk.explore.problems.leetcode.p1041.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class RobotBoundedInCircleTest {

    private final RobotBoundedInCircle solution = new RobotBoundedInCircle();

    @Test
    void examples() {
        assertTrue(solution.isRobotBounded("GGLLGG"));
        assertFalse(solution.isRobotBounded("GG"));
        assertTrue(solution.isRobotBounded("GL"));
        assertFalse(solution.isRobotBounded("GLRG"));
        assertFalse(solution.isRobotBounded("GLGLGGLGL"));
    }
}
