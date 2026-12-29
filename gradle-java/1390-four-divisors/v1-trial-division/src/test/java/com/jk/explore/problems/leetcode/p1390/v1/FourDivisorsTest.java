package com.jk.explore.problems.leetcode.p1390.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class FourDivisorsTest {

    private final FourDivisors solution = new FourDivisors();

    @Test
    void examples() {
        assertEquals(32, solution.sumFourDivisors(new int[]{21, 4, 7}));
        assertEquals(64, solution.sumFourDivisors(new int[]{21, 21}));
        assertEquals(0, solution.sumFourDivisors(new int[]{1, 2, 3, 4, 5}));
        assertEquals(33, solution.sumFourDivisors(new int[]{8, 10, 16}));
    }
}
