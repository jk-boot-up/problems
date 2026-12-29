package com.jk.explore.problems.leetcode.p1306.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class JumpGameThreeTest {

    private final JumpGameThree solution = new JumpGameThree();

    @Test
    void examples() {
        assertTrue(solution.canReach(new int[]{4, 2, 3, 0, 3, 1, 2}, 5));
        assertTrue(solution.canReach(new int[]{4, 2, 3, 0, 3, 1, 2}, 0));
        assertFalse(solution.canReach(new int[]{3, 0, 2, 1, 2}, 2));
        assertTrue(solution.canReach(new int[]{0}, 0));
    }
}
