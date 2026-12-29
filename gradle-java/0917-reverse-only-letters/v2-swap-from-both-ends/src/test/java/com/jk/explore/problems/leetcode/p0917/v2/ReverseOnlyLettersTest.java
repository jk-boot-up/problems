package com.jk.explore.problems.leetcode.p0917.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class ReverseOnlyLettersTest {

    private final ReverseOnlyLetters solution = new ReverseOnlyLetters();

    @Test
    void examples() {
        assertEquals("dc-ba", solution.reverseOnlyLetters("ab-cd"));
        assertEquals("j-Ih-gfE-dCba", solution.reverseOnlyLetters("a-bC-dEf-ghIj"));
        assertEquals("Qedo1ct-eeLg=ntse-T!", solution.reverseOnlyLetters("Test1ng-Leet=code-Q!"));
        assertEquals("7_28]", solution.reverseOnlyLetters("7_28]"));
    }
}
