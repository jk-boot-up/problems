package com.jk.explore.problems.leetcode.p1758.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class AlternatingBinaryStringTest {

    private final AlternatingBinaryString solution = new AlternatingBinaryString();

    @Test
    void examples() {
        assertEquals(1, solution.minOperations("0100"));
        assertEquals(0, solution.minOperations("10"));
        assertEquals(2, solution.minOperations("1111"));
    }
}
