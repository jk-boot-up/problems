package com.jk.explore.problems.leetcode.p0761.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class SpecialBinaryStringTest {

    private final SpecialBinaryString solution = new SpecialBinaryString();

    @Test
    void examples() {
        assertEquals("11100100", solution.makeLargestSpecial("11011000"));
        assertEquals("10", solution.makeLargestSpecial("10"));
        assertEquals("110010", solution.makeLargestSpecial("101100"));
        assertEquals("1110010010", solution.makeLargestSpecial("1011011000"));
    }
}
