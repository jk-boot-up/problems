package com.jk.explore.problems.leetcode.p3234.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class DominantOnesTest {

    private final DominantOnes solution = new DominantOnes();

    @Test
    void examples() {
        assertEquals(5, solution.numberOfSubstrings("00011"));
        assertEquals(16, solution.numberOfSubstrings("101101"));
        assertEquals(0, solution.numberOfSubstrings("0"));
        assertEquals(10, solution.numberOfSubstrings("1111"));
    }
}
