package com.jk.explore.problems.leetcode.p2210.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class HillsAndValleysTest {

    private final HillsAndValleys solution = new HillsAndValleys();

    @Test
    void examples() {
        assertEquals(3, solution.countHillValley(new int[]{2, 4, 1, 1, 6, 5}));
        assertEquals(0, solution.countHillValley(new int[]{6, 6, 5, 5, 4, 1}));
        assertEquals(0, solution.countHillValley(new int[]{1, 1, 1}));
    }
}
