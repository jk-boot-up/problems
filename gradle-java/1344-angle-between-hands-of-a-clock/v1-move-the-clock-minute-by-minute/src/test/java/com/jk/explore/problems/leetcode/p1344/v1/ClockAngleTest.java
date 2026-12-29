package com.jk.explore.problems.leetcode.p1344.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class ClockAngleTest {

    private final ClockAngle solution = new ClockAngle();

    @Test
    void examples() {
        assertEquals(165.0, solution.angleClock(12, 30), 1e-5);
        assertEquals(75.0, solution.angleClock(3, 30), 1e-5);
        assertEquals(7.5, solution.angleClock(3, 15), 1e-5);
        assertEquals(0.0, solution.angleClock(12, 0), 1e-5);
        assertEquals(76.5, solution.angleClock(1, 57), 1e-5);
    }
}
