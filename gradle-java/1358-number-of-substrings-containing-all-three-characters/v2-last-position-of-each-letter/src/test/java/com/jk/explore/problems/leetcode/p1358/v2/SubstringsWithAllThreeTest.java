package com.jk.explore.problems.leetcode.p1358.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class SubstringsWithAllThreeTest {

    private final SubstringsWithAllThree solution = new SubstringsWithAllThree();

    @Test
    void examples() {
        assertEquals(10, solution.numberOfSubstrings("abcabc"));
        assertEquals(3, solution.numberOfSubstrings("aaacb"));
        assertEquals(1, solution.numberOfSubstrings("abc"));
        assertEquals(0, solution.numberOfSubstrings("aabb"));
    }
}
