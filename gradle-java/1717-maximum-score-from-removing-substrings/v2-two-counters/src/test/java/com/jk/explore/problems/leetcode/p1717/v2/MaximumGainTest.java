package com.jk.explore.problems.leetcode.p1717.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MaximumGainTest {

    private final MaximumGain solution = new MaximumGain();

    @Test
    void examples() {
        assertEquals(19, solution.maximumGain("cdbcbbaaabab", 4, 5));
        assertEquals(20, solution.maximumGain("aabbaaxybbaabb", 5, 4));
        assertEquals(0, solution.maximumGain("aaa", 1, 1));
        assertEquals(7, solution.maximumGain("ab", 7, 9));
    }
}
