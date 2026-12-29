package com.jk.explore.problems.leetcode.p2544.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class AlternatingDigitsTest {

    private final AlternatingDigits solution = new AlternatingDigits();

    @Test
    void examples() {
        assertEquals(4, solution.alternateDigitSum(521));
        assertEquals(1, solution.alternateDigitSum(111));
        assertEquals(0, solution.alternateDigitSum(886996));
    }
}
