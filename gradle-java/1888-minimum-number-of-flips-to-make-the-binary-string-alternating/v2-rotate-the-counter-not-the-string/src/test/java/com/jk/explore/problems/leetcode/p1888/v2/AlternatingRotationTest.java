package com.jk.explore.problems.leetcode.p1888.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class AlternatingRotationTest {

    private final AlternatingRotation solution = new AlternatingRotation();

    @Test
    void examples() {
        assertEquals(2, solution.minFlips("111000"));
        assertEquals(0, solution.minFlips("010"));
        assertEquals(1, solution.minFlips("1110"));
        assertEquals(0, solution.minFlips("01001"));
        assertEquals(0, solution.minFlips("1"));
    }
}
