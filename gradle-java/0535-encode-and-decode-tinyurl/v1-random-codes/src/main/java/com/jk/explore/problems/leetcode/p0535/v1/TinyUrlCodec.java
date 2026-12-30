package com.jk.explore.problems.leetcode.p0535.v1;

import java.util.Random;

public class TinyUrlCodec {

    private static final String SYMBOLS = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ";
    private static final String BASE = "http://tinyurl.com/";
    private final MyHashMap<String, String> byCode = new MyHashMap<>();
    private final Random random = new Random();

    public String encode(String longUrl) {
        String code;
        do {
            StringBuilder b = new StringBuilder();
            for (int i = 0; i < 6; i++) b.append(SYMBOLS.charAt(random.nextInt(62)));
            code = b.toString();
        } while (byCode.containsKey(code));
        byCode.put(code, longUrl);
        return BASE + code;
    }

    public String decode(String shortUrl) {
        return byCode.get(shortUrl.substring(BASE.length()));
    }
}
