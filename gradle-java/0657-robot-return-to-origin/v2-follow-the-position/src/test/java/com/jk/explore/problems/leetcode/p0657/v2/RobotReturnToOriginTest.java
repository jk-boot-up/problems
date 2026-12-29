package com.jk.explore.problems.leetcode.p0657.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class RobotReturnToOriginTest {

    private final RobotReturnToOrigin solution = new RobotReturnToOrigin();

    @Test
    void examples() {
        assertTrue(solution.judgeCircle("UD"));
        assertFalse(solution.judgeCircle("LL"));
        assertTrue(solution.judgeCircle("URDL"));
        assertFalse(solution.judgeCircle("UDL"));
    }
}
