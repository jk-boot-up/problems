package com.jk.explore.problems.leetcode.p1415.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class HappyStringTest {

    private final HappyString solution = new HappyString();

    @Test
    void examples() {
        assertEquals("c", solution.getHappyString(1, 3));
        assertEquals("", solution.getHappyString(1, 4));
        assertEquals("cab", solution.getHappyString(3, 9));
        assertEquals("abab", solution.getHappyString(4, 1));
    }
}
