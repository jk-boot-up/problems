package com.jk.explore.problems.leetcode.p1797.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class AuthenticationManagerTest {

    @Test
    void examples() {
        AuthenticationManager m = new AuthenticationManager(5);
        m.renew("aaa", 1);
        m.generate("aaa", 2);
        assertEquals(1, m.countUnexpiredTokens(6));
        m.generate("bbb", 7);
        m.renew("aaa", 8);
        m.renew("bbb", 10);
        assertEquals(0, m.countUnexpiredTokens(15));
        m.generate("c", 16);
        m.renew("c", 18);
        assertEquals(1, m.countUnexpiredTokens(21));
        assertEquals(0, m.countUnexpiredTokens(23));
    }
}
