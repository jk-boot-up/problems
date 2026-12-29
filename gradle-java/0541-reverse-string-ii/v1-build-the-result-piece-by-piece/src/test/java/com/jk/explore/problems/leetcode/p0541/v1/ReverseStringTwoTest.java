package com.jk.explore.problems.leetcode.p0541.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class ReverseStringTwoTest {

    private final ReverseStringTwo solution = new ReverseStringTwo();

    @Test
    void examples() {
        assertEquals("bacdfeg", solution.reverseStr("abcdefg", 2));
        assertEquals("bacd", solution.reverseStr("abcd", 2));
        assertEquals("cba", solution.reverseStr("abc", 5));
        assertEquals("abc", solution.reverseStr("abc", 1));
    }
}
