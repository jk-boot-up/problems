package com.jk.explore.problems.leetcode.p2592.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MaximizeGreatnessTest {

    private final MaximizeGreatness solution = new MaximizeGreatness();

    @Test
    void examples() {
        assertEquals(4, solution.maximizeGreatness(new int[]{1, 3, 5, 2, 1, 3, 1}));
        assertEquals(3, solution.maximizeGreatness(new int[]{1, 2, 3, 4}));
        assertEquals(0, solution.maximizeGreatness(new int[]{5, 5, 5}));
    }
}
