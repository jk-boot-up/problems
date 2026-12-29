package com.jk.explore.problems.leetcode.p0474.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class OnesAndZeroesTest {

    private final OnesAndZeroes solution = new OnesAndZeroes();

    @Test
    void examples() {
        assertEquals(4, solution.findMaxForm(new String[]{"10","0001","111001","1","0"}, 5, 3));
        assertEquals(2, solution.findMaxForm(new String[]{"10","0","1"}, 1, 1));
        assertEquals(0, solution.findMaxForm(new String[]{"000"}, 1, 1));
    }
}
