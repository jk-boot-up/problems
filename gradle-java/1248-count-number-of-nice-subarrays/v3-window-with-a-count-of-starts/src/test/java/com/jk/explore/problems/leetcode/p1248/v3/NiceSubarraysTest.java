package com.jk.explore.problems.leetcode.p1248.v3;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class NiceSubarraysTest {

    private final NiceSubarrays solution = new NiceSubarrays();

    @Test
    void examples() {
        assertEquals(2, solution.numberOfSubarrays(new int[]{1, 1, 2, 1, 1}, 3));
        assertEquals(0, solution.numberOfSubarrays(new int[]{2, 4, 6}, 1));
        assertEquals(16, solution.numberOfSubarrays(new int[]{2, 2, 2, 1, 2, 2, 1, 2, 2, 2}, 2));
        assertEquals(3, solution.numberOfSubarrays(new int[]{1, 3, 5}, 1));
    }
}
