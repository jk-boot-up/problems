package com.jk.explore.problems.leetcode.p0495.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class PoisonedDurationTest {

    private final PoisonedDuration solution = new PoisonedDuration();

    @Test
    void examples() {
        assertEquals(4, solution.findPoisonedDuration(new int[]{1, 4}, 2));
        assertEquals(3, solution.findPoisonedDuration(new int[]{1, 2}, 2));
        assertEquals(0, solution.findPoisonedDuration(new int[]{1, 2}, 0));
        assertEquals(5, solution.findPoisonedDuration(new int[]{3}, 5));
    }
}
