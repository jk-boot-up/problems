package com.jk.explore.problems.leetcode.p0405.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class ToHexTest {

    private final ToHex solution = new ToHex();

    @Test
    void examples() {
        assertEquals("1a", solution.toHex(26));
        assertEquals("ffffffff", solution.toHex(-1));
        assertEquals("0", solution.toHex(0));
        assertEquals("80000000", solution.toHex(Integer.MIN_VALUE));
    }
}
