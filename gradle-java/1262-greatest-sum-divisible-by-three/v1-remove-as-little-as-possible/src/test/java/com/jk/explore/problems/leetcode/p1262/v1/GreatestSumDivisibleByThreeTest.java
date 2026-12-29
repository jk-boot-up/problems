package com.jk.explore.problems.leetcode.p1262.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class GreatestSumDivisibleByThreeTest {

    private final GreatestSumDivisibleByThree solution = new GreatestSumDivisibleByThree();

    @Test
    void examples() {
        assertEquals(18, solution.maxSumDivThree(new int[]{3, 6, 5, 1, 8}));
        assertEquals(0, solution.maxSumDivThree(new int[]{4}));
        assertEquals(12, solution.maxSumDivThree(new int[]{1, 2, 3, 4, 4}));
        assertEquals(15, solution.maxSumDivThree(new int[]{2, 6, 2, 2, 7}));
    }
}
