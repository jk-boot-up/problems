package com.jk.explore.problems.leetcode.p1876.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class GoodSubstringsOfThreeTest {

    private final GoodSubstringsOfThree solution = new GoodSubstringsOfThree();

    @Test
    void examples() {
        assertEquals(1, solution.countGoodSubstrings("xyzzaz"));
        assertEquals(4, solution.countGoodSubstrings("aababcabc"));
        assertEquals(0, solution.countGoodSubstrings("ab"));
    }
}
