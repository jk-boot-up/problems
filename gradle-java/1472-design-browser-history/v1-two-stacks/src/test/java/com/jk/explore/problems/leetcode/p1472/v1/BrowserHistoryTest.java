package com.jk.explore.problems.leetcode.p1472.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class BrowserHistoryTest {

    @Test
    void examples() {
        BrowserHistory b = new BrowserHistory("leetcode.com");
        b.visit("google.com");
        b.visit("facebook.com");
        b.visit("youtube.com");
        assertEquals("facebook.com", b.back(1));
        assertEquals("google.com", b.back(1));
        assertEquals("facebook.com", b.forward(1));
        b.visit("linkedin.com");
        assertEquals("linkedin.com", b.forward(2));
        assertEquals("google.com", b.back(2));
        assertEquals("leetcode.com", b.back(7));
    }
}
