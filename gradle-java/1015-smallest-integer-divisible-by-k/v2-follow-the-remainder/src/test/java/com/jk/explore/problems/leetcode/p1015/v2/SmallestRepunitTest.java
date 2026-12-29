package com.jk.explore.problems.leetcode.p1015.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class SmallestRepunitTest {

    private final SmallestRepunit solution = new SmallestRepunit();

    @Test
    void examples() {
        assertEquals(1, solution.smallestRepunitDivByK(1));
        assertEquals(-1, solution.smallestRepunitDivByK(2));
        assertEquals(3, solution.smallestRepunitDivByK(3));
        assertEquals(6, solution.smallestRepunitDivByK(7));
        assertEquals(-1, solution.smallestRepunitDivByK(5));
        assertEquals(45, solution.smallestRepunitDivByK(99999));
    }
}
