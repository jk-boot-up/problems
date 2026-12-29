package com.jk.explore.problems.leetcode.p0961.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class RepeatedNTimesTest {

    private final RepeatedNTimes solution = new RepeatedNTimes();

    @Test
    void examples() {
        assertEquals(3, solution.repeatedNTimes(new int[]{1, 2, 3, 3}));
        assertEquals(2, solution.repeatedNTimes(new int[]{2, 1, 2, 5, 3, 2}));
        assertEquals(5, solution.repeatedNTimes(new int[]{5, 1, 5, 2, 5, 3, 5, 4}));
        assertEquals(9, solution.repeatedNTimes(new int[]{9, 5, 6, 9}));
    }
}
