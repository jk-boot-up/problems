package com.jk.explore.problems.leetcode.p0992.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class SubarraysKDistinctTest {

    private final SubarraysKDistinct solution = new SubarraysKDistinct();

    @Test
    void examples() {
        assertEquals(7, solution.subarraysWithKDistinct(new int[]{1, 2, 1, 2, 3}, 2));
        assertEquals(3, solution.subarraysWithKDistinct(new int[]{1, 2, 1, 3, 4}, 3));
        assertEquals(1, solution.subarraysWithKDistinct(new int[]{1}, 1));
        assertEquals(6, solution.subarraysWithKDistinct(new int[]{2, 2, 2}, 1));
    }
}
