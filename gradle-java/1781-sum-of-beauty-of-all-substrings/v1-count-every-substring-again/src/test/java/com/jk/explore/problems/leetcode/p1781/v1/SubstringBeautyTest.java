package com.jk.explore.problems.leetcode.p1781.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class SubstringBeautyTest {

    private final SubstringBeauty solution = new SubstringBeauty();

    @Test
    void examples() {
        assertEquals(5, solution.beautySum("aabcb"));
        assertEquals(17, solution.beautySum("aabcbaa"));
        assertEquals(0, solution.beautySum("abc"));
    }
}
