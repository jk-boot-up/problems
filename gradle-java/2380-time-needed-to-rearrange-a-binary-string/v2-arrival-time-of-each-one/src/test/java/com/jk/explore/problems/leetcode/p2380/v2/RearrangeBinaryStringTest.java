package com.jk.explore.problems.leetcode.p2380.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class RearrangeBinaryStringTest {

    private final RearrangeBinaryString solution = new RearrangeBinaryString();

    @Test
    void examples() {
        assertEquals(4, solution.secondsToRemoveOccurrences("0110101"));
        assertEquals(0, solution.secondsToRemoveOccurrences("11100"));
        assertEquals(3, solution.secondsToRemoveOccurrences("0001"));
        assertEquals(3, solution.secondsToRemoveOccurrences("0111"));
    }
}
