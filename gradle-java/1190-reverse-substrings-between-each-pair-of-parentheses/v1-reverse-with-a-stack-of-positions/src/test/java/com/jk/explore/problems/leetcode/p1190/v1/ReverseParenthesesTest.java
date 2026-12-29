package com.jk.explore.problems.leetcode.p1190.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class ReverseParenthesesTest {

    private final ReverseParentheses solution = new ReverseParentheses();

    @Test
    void examples() {
        assertEquals("dcba", solution.reverseParentheses("(abcd)"));
        assertEquals("iloveu", solution.reverseParentheses("(u(love)i)"));
        assertEquals("leetcode", solution.reverseParentheses("(ed(et(oc))el)"));
        assertEquals("abc", solution.reverseParentheses("abc"));
        assertEquals("abfedcg", solution.reverseParentheses("ab(cdef)g"));
    }
}
