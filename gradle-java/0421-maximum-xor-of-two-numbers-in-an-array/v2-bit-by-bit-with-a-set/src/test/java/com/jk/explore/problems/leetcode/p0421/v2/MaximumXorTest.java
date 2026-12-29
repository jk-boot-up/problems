package com.jk.explore.problems.leetcode.p0421.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MaximumXorTest {

    private final MaximumXor solution = new MaximumXor();

    @Test
    void examples() {
        assertEquals(28, solution.findMaximumXOR(new int[]{3, 10, 5, 25, 2, 8}));
        assertEquals(127, solution.findMaximumXOR(new int[]{14, 70, 53, 83, 49, 91, 36, 80, 92, 51, 66, 70}));
        assertEquals(0, solution.findMaximumXOR(new int[]{7}));
        assertEquals(2147483647, solution.findMaximumXOR(new int[]{0, 2147483647}));
    }
}
