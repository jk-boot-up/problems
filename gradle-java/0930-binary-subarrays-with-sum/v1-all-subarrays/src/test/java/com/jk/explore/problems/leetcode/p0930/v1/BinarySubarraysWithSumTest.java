package com.jk.explore.problems.leetcode.p0930.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class BinarySubarraysWithSumTest {

    private final BinarySubarraysWithSum solution = new BinarySubarraysWithSum();

    @Test
    void examples() {
        assertEquals(4, solution.numSubarraysWithSum(new int[]{1, 0, 1, 0, 1}, 2));
        assertEquals(15, solution.numSubarraysWithSum(new int[]{0, 0, 0, 0, 0}, 0));
        assertEquals(0, solution.numSubarraysWithSum(new int[]{0, 0}, 1));
        assertEquals(4, solution.numSubarraysWithSum(new int[]{0, 1, 0, 0}, 0));
    }
}
