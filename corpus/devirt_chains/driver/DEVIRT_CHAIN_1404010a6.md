# Devirtualized pseudocode — chain driver_1404010a6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404010a6` |
| seed | `0x38c3098ca6ed81bf` |
| insns_emulated | `4000` |
| expected_insns | `1111` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xeb4008b8af298270` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1080 |
| raw mem_writes | 6854 |
| stmts after lifting | 7934 |
| constant-only writes before fold | 7050 |
| constant-only writes after fold  | 7050 |
| byte-stores coalesced | 121 |
| stmts killed by DCE | 6348 |
| CSE duplicate RHS avoided | 16 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.20 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x5a6b26e596f3ebda
   rdx = 0xeb4008b8af296c90
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xeb4008b8af298272
```

## CSE common sub-expressions

```
    t1 = (v5367 ^ v5363)
    t2 = (v5369 * v5363)
    t3 = (v5380 >> 0x3c)
    t4 = (v5389 >> 0x20)
    t5 = (v5391 >> (zext<64>(extract<7:0>(v5382)) & 0x3f))
    t6 = (v5398 ^ v5376)
    t7 = (v5415 * v5363)
    t8 = (v5428 ^ v5426)
    t9 = (v5432 * v5426)
   t10 = (v5443 >> 0x3c)
   t11 = (v5452 >> 0x20)
   t12 = (v5454 >> (zext<64>(extract<7:0>(v5445)) & 0x3f))
   t13 = (v5461 ^ v5439)
   t14 = (v5468 * v5426)
   t15 = (v5475 ^ v5422)
   t16 = (v5486 ^ v5479)
   t17 = (v5365 ^ v5495)
   t18 = (v5497 * v5495)
   t19 = (v5508 >> 0x3c)
   t20 = (v5517 >> 0x20)
   t21 = (v5519 >> (zext<64>(extract<7:0>(v5510)) & 0x3f))
   t22 = (v5526 ^ v5504)
   t23 = (v5533 * v5495)
   t24 = (v5540 ^ v5422)
   t25 = (v5553 ^ v5551)
   t26 = (v5557 * v5551)
   t27 = (v5568 >> 0x3c)
   t28 = (v5577 >> 0x20)
   t29 = (v5579 >> (zext<64>(extract<7:0>(v5570)) & 0x3f))
   t30 = (v5593 ^ v5544)
   t31 = (v5595 | v5488)
   t32 = (v5586 ^ v5564)
   t33 = (v5609 * v5551)
   t34 = (v5616 ^ v5422)
   t35 = (v5627 ^ v5620)
   t36 = (v5629 | v5602)
   t37 = concat(0x0, ((v5700 == 1) ? 0x1 : 0x0))
   t38 = (v5740 ^ v5738)
   t39 = (v5742 * v5738)
   t40 = (v5753 >> 0x3c)
   t41 = (v5762 >> 0x20)
   t42 = (v5764 >> (zext<64>(extract<7:0>(v5755)) & 0x3f))
   t43 = (v5771 ^ v5749)
   t44 = (v5791 * v5738)
   t45 = (v5798 ^ v5422)
   t46 = (v5854 + v5846)
   t47 = (v6005 * v6007)
   t48 = (v6045 * v6007)
   t49 = (v6463 - v6264)
   t50 = (v6700 + v3418)
   t51 = (v6702 + v6683)
   t52 = zext<?>(v6849)
   t53 = zext<?>(v6857)
   t54 = zext<?>(v6872)
   t55 = zext<?>(v6875)
   t56 = zext<?>(v6883)
   t57 = (v6898 >> 0x1d)
   t58 = zext<?>(v6909)
   t59 = zext<?>(v6912)
   t60 = zext<?>(v6929)
   t61 = zext<?>(v6932)
   t62 = concat(0x0, (((~(v6966) & ~(v6970)) == 1) ? 0x1 : 0x0))
   t63 = zext<?>(v6984)
   t64 = zext<?>(v7000)
   t65 = zext<?>(v7009)
   t66 = (v7001 << 0x1d)
   t67 = (v7038 >> 0x3a)
   t68 = concat(0x0, extract<7:0>(v7040))
   t69 = concat(extract<63:8>(v6913), 0x0)
   t70 = concat(extract<63:8>(v7131), (((~(v7099) & ~(v7103)) == 1) ? 0x1 : 0x0))
   t71 = zext<?>(v7170)
   t72 = zext<?>(v7179)
   t73 = concat(extract<63:8>(v7180), ((v7193 == 1) ? 0x1 : 0x0))
   t74 = concat(0x0, ((((~(v6966) & ~(v6970)) == 1) ? 0x1 : 0x0) & ((v7193 == 1) ? 0x1 : 0x0)))
   t75 = concat(0x0, (((((~(v6966) & ~(v6970)) == 1) ? 0x1 : 0x0) & ((v7193 == 1) ? 0x1 : 0x0)) | (((~(v7099) & ~(v7103)) == 1) ? 0x1 : 0x0)))
   t76 = concat(0x0, ((((((~(v6966) & ~(v6970)) == 1) ? 0x1 : 0x0) & ((v7193 == 1) ? 0x1 : 0x0)) | (((~(v7099) & ~(v7103)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7040)))
   t77 = concat(0x0, (extract<7:0>(v7040) - ((((((~(v6966) & ~(v6970)) == 1) ? 0x1 : 0x0) & ((v7193 == 1) ? 0x1 : 0x0)) | (((~(v7099) & ~(v7103)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7040))))
   t78 = (v7243 & v7024)
   t79 = zext<?>(v7253)
   t80 = (v7254 << 0x3a)
   t81 = (v7245 | v7256)
   t82 = (v7306 - v7263)
   t83 = (v7316 + v7263)
   t84 = (v7488 * v7490)
   t85 = (v7520 * v7518)
   t86 = (v7522 + v7492)
   t87 = (v7540 * v7490)
   t88 = (v7536 + v7542)
   t89 = (v7514 * v7486)
   t90 = (v7558 + v7546)
   t91 = (v7490 * v7518)
   t92 = (v7560 + v7554)
   t93 = (v7568 + v7554)
   t94 = (v7968 - v7897)
   t95 = -(v8001)
   t96 = (v8025 * v8027)
   t97 = (v8029 - v8017)
   t98 = (v7827 - v8017)
   t99 = (v8027 - v8017)
  t100 = (v8130 - v7634)
  t101 = (v8158 + v8156)
  t102 = extract<63:56>(v2048)
  t103 = extract<55:48>(v2048)
  t104 = extract<47:40>(v2048)
  t105 = extract<39:32>(v2048)
  t106 = extract<31:24>(v2048)
  t107 = extract<23:16>(v2048)
  t108 = extract<15:8>(v2048)
  t109 = extract<63:56>(v2050)
  t110 = extract<55:48>(v2050)
  t111 = extract<47:40>(v2050)
  t112 = extract<39:32>(v2050)
  t113 = extract<31:24>(v2050)
  t114 = extract<23:16>(v2050)
  t115 = extract<15:8>(v2050)
  t116 = extract<63:56>(v2054)
  t117 = extract<55:48>(v2054)
  t118 = extract<47:40>(v2054)
  t119 = extract<39:32>(v2054)
  t120 = extract<31:24>(v2054)
  t121 = extract<23:16>(v2054)
  t122 = extract<15:8>(v2054)
  t123 = extract<63:56>(v2058)
  t124 = extract<55:48>(v2058)
  t125 = extract<47:40>(v2058)
  t126 = extract<39:32>(v2058)
  t127 = extract<31:24>(v2058)
  t128 = extract<23:16>(v2058)
  t129 = extract<15:8>(v2058)
  t130 = extract<63:56>(v2056)
  t131 = extract<55:48>(v2056)
  t132 = extract<47:40>(v2056)
  t133 = extract<39:32>(v2056)
  t134 = extract<31:24>(v2056)
  t135 = extract<23:16>(v2056)
  t136 = extract<15:8>(v2056)
  t137 = extract<63:56>(v2051)
  t138 = extract<55:48>(v2051)
  t139 = extract<47:40>(v2051)
  t140 = extract<39:32>(v2051)
  t141 = extract<31:24>(v2051)
  t142 = extract<23:16>(v2051)
  t143 = extract<15:8>(v2051)
  t144 = extract<63:56>(v2053)
  t145 = extract<55:48>(v2053)
  t146 = extract<47:40>(v2053)
  t147 = extract<39:32>(v2053)
  t148 = extract<31:24>(v2053)
  t149 = extract<23:16>(v2053)
  t150 = extract<15:8>(v2053)
  t151 = extract<63:56>(v2055)
  t152 = extract<55:48>(v2055)
  t153 = extract<47:40>(v2055)
  t154 = extract<39:32>(v2055)
  t155 = extract<31:24>(v2055)
  t156 = extract<23:16>(v2055)
  t157 = extract<15:8>(v2055)
  t158 = extract<63:56>(v2057)
  t159 = extract<55:48>(v2057)
  t160 = extract<47:40>(v2057)
  t161 = extract<39:32>(v2057)
  t162 = extract<31:24>(v2057)
  t163 = extract<23:16>(v2057)
  t164 = extract<15:8>(v2057)
  t165 = extract<63:56>(v2403)
  t166 = extract<55:48>(v2403)
  t167 = extract<47:40>(v2403)
  t168 = extract<39:32>(v2403)
  t169 = extract<31:24>(v2403)
  t170 = extract<23:16>(v2403)
  t171 = extract<15:8>(v2403)
  t172 = extract<63:56>(v2059)
  t173 = extract<55:48>(v2059)
  t174 = extract<47:40>(v2059)
  t175 = extract<39:32>(v2059)
  t176 = extract<31:24>(v2059)
  t177 = extract<23:16>(v2059)
  t178 = extract<15:8>(v2059)
  t179 = extract<63:56>(v2049)
  t180 = extract<55:48>(v2049)
  t181 = extract<47:40>(v2049)
  t182 = extract<39:32>(v2049)
  t183 = extract<31:24>(v2049)
  t184 = extract<23:16>(v2049)
  t185 = extract<15:8>(v2049)
  t186 = extract<63:56>(v3379)
  t187 = extract<55:48>(v3379)
  t188 = extract<47:40>(v3379)
  t189 = extract<39:32>(v3379)
  t190 = extract<31:24>(v3379)
  t191 = extract<23:16>(v3379)
  t192 = extract<15:8>(v3379)
  t193 = extract<63:56>(v3392)
  t194 = extract<55:48>(v3392)
  t195 = extract<47:40>(v3392)
  t196 = extract<39:32>(v3392)
  t197 = extract<31:24>(v3392)
  t198 = extract<23:16>(v3392)
  t199 = extract<15:8>(v3392)
  t200 = extract<63:56>(v3418)
  t201 = extract<55:48>(v3418)
  t202 = extract<47:40>(v3418)
  t203 = extract<39:32>(v3418)
  t204 = extract<31:24>(v3418)
  t205 = extract<23:16>(v3418)
  t206 = extract<15:8>(v3418)
  t207 = extract<63:56>(v3433)
  t208 = extract<55:48>(v3433)
  t209 = extract<47:40>(v3433)
  t210 = extract<39:32>(v3433)
  t211 = extract<31:24>(v3433)
  t212 = extract<23:16>(v3433)
  t213 = extract<15:8>(v3433)
  t214 = extract<63:56>(v3446)
  t215 = extract<55:48>(v3446)
  t216 = extract<47:40>(v3446)
  t217 = extract<39:32>(v3446)
  t218 = extract<31:24>(v3446)
  t219 = extract<23:16>(v3446)
  t220 = extract<15:8>(v3446)
  t221 = extract<63:56>(v3459)
  t222 = extract<55:48>(v3459)
  t223 = extract<47:40>(v3459)
  t224 = extract<39:32>(v3459)
  t225 = extract<31:24>(v3459)
  t226 = extract<23:16>(v3459)
  t227 = extract<15:8>(v3459)
  t228 = extract<63:56>(v3472)
  t229 = extract<55:48>(v3472)
  t230 = extract<47:40>(v3472)
  t231 = extract<39:32>(v3472)
  t232 = extract<31:24>(v3472)
  t233 = extract<23:16>(v3472)
  t234 = extract<15:8>(v3472)
  t235 = extract<63:56>(v3485)
  t236 = extract<55:48>(v3485)
  t237 = extract<47:40>(v3485)
  t238 = extract<39:32>(v3485)
  t239 = extract<31:24>(v3485)
  t240 = extract<23:16>(v3485)
  t241 = extract<15:8>(v3485)
  t242 = extract<63:56>(v3498)
  t243 = extract<55:48>(v3498)
  t244 = extract<47:40>(v3498)
  t245 = extract<39:32>(v3498)
  t246 = extract<31:24>(v3498)
  t247 = extract<23:16>(v3498)
  t248 = extract<15:8>(v3498)
  t249 = extract<63:56>(v3511)
  t250 = extract<55:48>(v3511)
  t251 = extract<47:40>(v3511)
  t252 = extract<39:32>(v3511)
  t253 = extract<31:24>(v3511)
  t254 = extract<23:16>(v3511)
  t255 = extract<15:8>(v3511)
  t256 = extract<63:56>(v5802)
  t257 = extract<55:48>(v5802)
  t258 = extract<47:40>(v5802)
  t259 = extract<39:32>(v5802)
  t260 = extract<31:24>(v5802)
  t261 = extract<23:16>(v5802)
  t262 = extract<15:8>(v5802)
  t263 = extract<63:56>(v6546)
  t264 = extract<55:48>(v6546)
  t265 = extract<47:40>(v6546)
  t266 = extract<39:32>(v6546)
  t267 = extract<31:24>(v6546)
  t268 = extract<23:16>(v6546)
  t269 = extract<15:8>(v6546)
  t270 = extract<31:0>(v6847)
  t271 = (v6872 & 0x1fffffff)
  t272 = (v6857 & 0x1fffffff)
  t273 = extract<31:0>(v6902)
  t274 = (v6909 & 0x1fffffff)
  t275 = -(v6883)
  t276 = (v6929 & 0x1fffffff)
  t277 = -(extract<31:0>(v6972))
  t278 = (0x1fffffff & v7000)
  t279 = (v7009 - v6984)
  t280 = extract<63:56>(v7131)
  t281 = extract<55:48>(v7131)
  t282 = extract<47:40>(v7131)
  t283 = extract<39:32>(v7131)
  t284 = extract<31:24>(v7131)
  t285 = extract<23:16>(v7131)
  t286 = extract<15:8>(v7131)
  t287 = extract<63:56>(v6815)
  t288 = extract<55:48>(v6815)
  t289 = extract<47:40>(v6815)
  t290 = extract<39:32>(v6815)
  t291 = extract<31:24>(v6815)
  t292 = extract<23:16>(v6815)
  t293 = extract<15:8>(v6815)
  t294 = (v6932 + extract<31:0>(v6972))
  t295 = -(v7170)
  t296 = (v7179 & 0x1fffffff)
  t297 = (extract<7:0>(v7040) - ((((((~(v6966) & ~(v6970)) == 1) ? 0x1 : 0x0) & ((v7193 == 1) ? 0x1 : 0x0)) | (((~(v7099) & ~(v7103)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7040)))
  t298 = zext<?>(v7252)
  t299 = extract<63:56>(v7320)
  t300 = extract<55:48>(v7320)
  t301 = extract<47:40>(v7320)
  t302 = extract<39:32>(v7320)
  t303 = extract<31:24>(v7320)
  t304 = extract<23:16>(v7320)
  t305 = extract<15:8>(v7320)
  t306 = extract<63:56>(v7722)
  t307 = extract<55:48>(v7722)
  t308 = extract<47:40>(v7722)
  t309 = extract<39:32>(v7722)
  t310 = extract<31:24>(v7722)
  t311 = extract<23:16>(v7722)
  t312 = extract<15:8>(v7722)
  t313 = extract<63:56>(v7796)
  t314 = extract<55:48>(v7796)
  t315 = extract<47:40>(v7796)
  t316 = extract<39:32>(v7796)
  t317 = extract<31:24>(v7796)
  t318 = extract<23:16>(v7796)
  t319 = extract<15:8>(v7796)
  t320 = extract<63:56>(v7829)
  t321 = extract<55:48>(v7829)
  t322 = extract<47:40>(v7829)
  t323 = extract<39:32>(v7829)
  t324 = extract<31:24>(v7829)
  t325 = extract<23:16>(v7829)
  t326 = extract<15:8>(v7829)
  t327 = extract<63:56>(v7982)
  t328 = extract<55:48>(v7982)
  t329 = extract<47:40>(v7982)
  t330 = extract<39:32>(v7982)
  t331 = extract<31:24>(v7982)
  t332 = extract<23:16>(v7982)
  t333 = extract<15:8>(v7982)
  t334 = extract<63:56>(v8111)
  t335 = extract<55:48>(v8111)
  t336 = extract<47:40>(v8111)
  t337 = extract<39:32>(v8111)
  t338 = extract<31:24>(v8111)
  t339 = extract<23:16>(v8111)
  t340 = extract<15:8>(v8111)
  t341 = extract<63:56>(v8482)
  t342 = extract<55:48>(v8482)
  t343 = extract<47:40>(v8482)
  t344 = extract<39:32>(v8482)
  t345 = extract<31:24>(v8482)
  t346 = extract<23:16>(v8482)
  t347 = extract<15:8>(v8482)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1421da1f2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141150881: mov rbp, rsp
    rbp = v2770;

    // 0x14115088b: mov r13, r12
    r13 = v2673;

    // 0x14115088e: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x141150896: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x14115089e: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x1411508ba: mov r8, rdx
    r8 = v2809;

    // 0x1411508d7: mov r9, rcx
    r9 = v2796;

    // 0x1411508da: mov r11, rcx
    r11 = v2796;

    // 0x1411508dd: xor r9, rax
    r9 = v2831;

    // 0x1411508e4: mov rcx, r9
    rcx = v2844;

    // 0x1411508eb: mov r10, r9
    r10 = v2844;

    // 0x1411508f8: mov r15, r10
    r15 = v2873;

    // 0x141150905: mov r10, r11
    r10 = v2835;

    // 0x141150908: mov r12, r11
    r12 = v2835;

    // 0x14115090b: xor r10, r9
    r10 = v2882;

    // 0x141150912: mov rcx, r10
    rcx = v2895;

    // 0x141150919: mov r11, r10
    r11 = v2895;

    // 0x141150951: mov r10, r12
    r10 = v2886;

    // 0x141150958: xor r10, rax
    r10 = v2975;

    // 0x14115095f: mov rcx, r10
    rcx = v2997;

    // 0x141150966: mov r11, r10
    r11 = v2997;

    // 0x141150999: or rcx, r9
    rcx = v2955;

    // 0x1411509a9: mov r10, r12
    r10 = v2886;

    // 0x1411509ac: xor r10, r9
    r10 = v3100;

    // 0x1411509b3: mov rcx, r10
    rcx = v3111;

    // 0x1411509ba: mov r11, r10
    r11 = v3111;

    // 0x1411509fa: imul rax, r15
    rax = v3199;

    // 0x141150a0b: mov r12, rbx
    r12 = v2798;

    // 0x141150a15: mov rcx, r9
    rcx = v3224;

    // 0x141150a4f: mov r9, r11
    r9 = v3288;

    // 0x141150a61: mov rax, r10
    rax = v3275;

    // 0x141150a64: or rax, rcx
    rax = v3332;

    // 0x141150a67: mov r10, rcx
    r10 = v3226;

    // 0x141150a6a: imul rdi, rax
    rdi = v3308;

    // 0x141150a78: mov rdi, qword ptr [r13]
    rdi = v2710;

    // 0x141150a83: mov rcx, qword ptr [r13 + 8]
    rcx = v2048;

    // 0x141150a8b: mov rdi, qword ptr [r13 + 0x30]
    rdi = v2050;

    // 0x141150a9b: mov rcx, qword ptr [r13 + 0x50]
    rcx = v2054;

    // 0x141150aa3: mov rbx, qword ptr [r13 + 0xc0]
    rbx = v2390;

    // 0x141150aaa: mov rdi, qword ptr [r13 + 0xe8]
    rdi = v2051;

    // 0x141150ab8: mov rdi, qword ptr [r13 + 0xf8]
    rdi = v2053;

    // 0x141150ac6: mov rdi, qword ptr [r13 + 0x100]
    rdi = v2055;

    // 0x141150ad4: mov rdi, qword ptr [r13 + 0x120]
    rdi = v2057;

    // 0x141150ae2: mov rdi, qword ptr [r13 + 0x150]
    rdi = v2403;

    // 0x141150af0: mov rdi, qword ptr [r13 + 0x158]
    rdi = v2059;

    // 0x141150afe: mov rdi, qword ptr [r13 + 0x170]
    rdi = v2049;

    // 0x141150b3e: imul rdi, r15
    rdi = v3558;

    // 0x141150b4b: mov r13, r14
    r13 = v2794;

    // 0x141150b51: imul rsi, rax
    rsi = v3572;

    // 0x141150b7d: imul rdi, r15
    rdi = v3648;

    // 0x141150b8d: mov r14, rbx
    r14 = v3431;

    // 0x141150b93: imul rsi, rax
    rsi = v3670;

    // 0x141150bbe: imul rdx, r15
    rdx = v3738;

    // 0x141150bc5: imul rsi, rax
    rsi = v3758;

    // 0x141150be6: mov rdx, r8
    rdx = v2813;

    // 0x141150c16: imul rdi, r15
    rdi = v3826;

    // 0x141150c1d: mov r11, qword ptr [rbp - 0x20]
    r11 = v3245;

    // 0x141150c25: mov rax, r9
    rax = v3292;

    // 0x141150c2b: sub rax, rdx
    rax = v3881;

    // 0x141150c3b: mov rsi, r13
    rsi = v3588;

    // 0x141150c48: add rcx, rdx
    rcx = v3920;

    // 0x141150c4f: add rcx, rdi
    rcx = v3928;

    // 0x141150c90: imul rdi, r15
    rdi = v3978;

    // 0x141150ca8: lea rdi, [rax + rcx]
    rdi = v3988;

    // 0x141150cdf: sub r9, r8
    r9 = v4103;

    // 0x141150cf2: add rax, rcx
    rax = v4129;

    // 0x141150cf5: add rax, r8
    rax = v4137;

    // 0x141150cfc: add rax, rdx
    rax = v4145;

    // 0x141150d3e: mov rsi, r12
    rsi = v3214;

    // 0x141150d44: sub rcx, rdi
    rcx = v4227;

    // 0x141150d57: add rax, rdi
    rax = v4253;

    // 0x141150d67: mov r14, rcx
    r14 = v4271;

    // 0x141150d78: mov r9, qword ptr [rbp - 0x48]
    r9 = v2886;

    // 0x141150d7c: mov r8, r9
    r8 = v4287;

    // 0x141150d7f: xor r8, rdi
    r8 = v4285;

    // 0x141150d86: mov rcx, r8
    rcx = v4298;

    // 0x141150d8d: mov rax, r8
    rax = v4298;

    // 0x141150d94: shr rax, cl
    rax = v4313;

    // 0x141150d97: add r14, rdx
    r14 = v4279;

    // 0x141150db2: mov rdi, r9
    rdi = v4287;

    // 0x141150db5: mov r14, r9
    r14 = v4287;

    // 0x141150db8: xor rdi, rdx
    rdi = v4357;

    // 0x141150dbf: mov rcx, rdi
    rcx = v4370;

    // 0x141150dc6: mov r8, rdi
    r8 = v4370;

    // 0x141150dd3: mov r9, r8
    r9 = v4399;

    // 0x141150de0: mov r8, r14
    r8 = v4361;

    // 0x141150de3: mov r12, r14
    r12 = v4361;

    // 0x141150de6: xor r8, rdi
    r8 = v4408;

    // 0x141150ded: mov rcx, r8
    rcx = v4421;

    // 0x141150df4: mov r14, r8
    r14 = v4421;

    // 0x141150e46: mov r14, r12
    r14 = v4412;

    // 0x141150e49: mov r13, r12
    r13 = v4412;

    // 0x141150e4c: xor r14, rdi
    r14 = v4529;

    // 0x141150e53: mov rcx, r14
    rcx = v4542;

    // 0x141150e5a: mov r12, r14
    r12 = v4542;

    // 0x141150e6e: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3526;

    // 0x141150e75: mov r10, qword ptr [rbp - 0x10]
    r10 = v3602;

    // 0x141150eb4: mov r9, r13
    r9 = v4533;

    // 0x141150eb7: xor r9, r8
    r9 = v4647;

    // 0x141150ebe: mov rcx, r9
    rcx = v4658;

    // 0x141150ec5: mov r14, r9
    r14 = v4658;

    // 0x141150efc: mov r8, rax
    r8 = v4739;

    // 0x141150f06: mov r12, rsi
    r12 = v4225;

    // 0x141150f10: mov rcx, r11
    rcx = v3873;

    // 0x141150f15: mov r9, rax
    r9 = v4776;

    // 0x141150f30: mov rdi, r13
    rdi = v4533;

    // 0x141150f33: xor rdi, rax
    rdi = v4814;

    // 0x141150f3a: mov rcx, rdi
    rcx = v4825;

    // 0x141150f41: mov r10, rdi
    r10 = v4825;

    // 0x141150f56: mov rax, r10
    rax = v4865;

    // 0x141150f6e: sub rdi, rdx
    rdi = v4889;

    // 0x141150f75: add rdi, rdx
    rdi = v4885;

    // 0x141150f78: sub rax, rdi
    rax = v4872;

    // 0x141150f92: mov r10, qword ptr [rbp - 0x18]
    r10 = v3405;

    // 0x141150f96: mov r9, r10
    r9 = v4931;

    // 0x141150fa0: mov rcx, r9
    rcx = v4942;

    // 0x141150fa7: mov rax, r9
    rax = v4942;

    // 0x141150fb5: add rsi, rdi
    rsi = v4903;

    // 0x141150fc9: mov r9, r10
    r9 = v4931;

    // 0x141150fcc: mov r15, r10
    r15 = v4931;

    // 0x141150fd6: mov rcx, r9
    rcx = v5007;

    // 0x141150fdd: mov rdi, r9
    rdi = v5007;

    // 0x141150ffb: mov r9, r10
    r9 = v4931;

    // 0x141151005: mov rcx, r9
    rcx = v5065;

    // 0x14115100c: mov r10, r9
    r10 = v5065;

    // 0x141151047: mov r9, r15
    r9 = v4998;

    // 0x141151051: mov rcx, r9
    rcx = v5148;

    // 0x141151058: mov r10, r9
    r10 = v5148;

    // 0x141151079: mov r14, qword ptr [rbp - 0x68]
    r14 = v3341;

    // 0x14115108d: sub rdi, rsi
    rdi = v5215;

    // 0x1411510b0: mov r10, r15
    r10 = v4998;

    // 0x1411510ba: mov rcx, r10
    rcx = v5269;

    // 0x1411510bd: mov r15, r10
    r15 = v5269;

    // 0x1411510e0: mov r8, r10
    r8 = v5327;

    // 0x1411510e3: sub r8, rsi
    r8 = v5345;

    // 0x1411510e6: sub r8, rdi
    r8 = v5347;

    // 0x1411510f3: mov r14, qword ptr [rbp - 0x78]
    r14 = v3418;

    // 0x1411510f7: mov r10, r14
    r10 = v5365;

    // 0x1411510fa: xor r10, r9
    r10 = t1;

    // 0x1411510fd: imul r10, r9
    r10 = t2;

    // 0x141151101: mov rcx, r10
    rcx = v5376;

    // 0x141151104: shr rcx, 0x3c
    rcx = t3;

    // 0x141151108: mov r15, r10
    r15 = v5376;

    // 0x14115110b: shr r15, 0x20
    r15 = t4;

    // 0x14115110f: shr r15, cl
    r15 = t5;

    // 0x14115111f: xor r15, r10
    r15 = t6;

    // 0x141151122: imul r15, r9
    r15 = t7;

    // 0x141151130: mov r9, r14
    r9 = v5365;

    // 0x141151133: mov r12, r14
    r12 = v5365;

    // 0x141151136: xor r9, r8
    r9 = t8;

    // 0x141151139: imul r9, r8
    r9 = t9;

    // 0x14115113d: mov rcx, r9
    rcx = v5439;

    // 0x141151140: shr rcx, 0x3c
    rcx = t10;

    // 0x141151144: mov r10, r9
    r10 = v5439;

    // 0x141151147: shr r10, 0x20
    r10 = t11;

    // 0x14115114b: shr r10, cl
    r10 = t12;

    // 0x14115114e: xor r10, r9
    r10 = t13;

    // 0x141151151: imul r10, r8
    r10 = t14;

    // 0x141151155: xor r10, r15
    r10 = t15;

    // 0x141151162: xor r8, r10
    r8 = t16;

    // 0x14115116f: xor r14, r10
    r14 = t17;

    // 0x141151172: imul r14, r10
    r14 = t18;

    // 0x141151176: mov rcx, r14
    rcx = v5504;

    // 0x141151179: shr rcx, 0x3c
    rcx = t19;

    // 0x14115117d: mov r9, r14
    r9 = v5504;

    // 0x141151180: shr r9, 0x20
    r9 = t20;

    // 0x141151184: shr r9, cl
    r9 = t21;

    // 0x141151187: xor r9, r14
    r9 = t22;

    // 0x14115118a: imul r9, r10
    r9 = t23;

    // 0x14115118e: xor r9, r15
    r9 = t24;

    // 0x14115119b: mov r14, r12
    r14 = v5430;

    // 0x14115119e: mov r13, r12
    r13 = v5430;

    // 0x1411511a1: xor r14, r10
    r14 = t25;

    // 0x1411511a4: imul r14, r10
    r14 = t26;

    // 0x1411511a8: mov rcx, r14
    rcx = v5564;

    // 0x1411511ab: shr rcx, 0x3c
    rcx = t27;

    // 0x1411511af: mov r12, r14
    r12 = v5564;

    // 0x1411511b2: shr r12, 0x20
    r12 = t28;

    // 0x1411511b6: shr r12, cl
    r12 = t29;

    // 0x1411511c3: xor rcx, r9
    rcx = t30;

    // 0x1411511c6: or rcx, r8
    rcx = t31;

    // 0x1411511c9: xor r12, r14
    r12 = t32;

    // 0x1411511cc: imul r12, r10
    r12 = t33;

    // 0x1411511d0: xor r12, r15
    r12 = t34;

    // 0x1411511dd: xor r9, r12
    r9 = t35;

    // 0x1411511e4: mov rax, qword ptr [rbp - 0x38]
    rax = v4090;

    // 0x1411511f3: add r8, rsi
    r8 = v4975;

    // 0x141151200: sub r14, r8
    r14 = v5661;

    // 0x141151212: or r9, rcx
    r9 = t36;

    // 0x14115121f: mov r9, qword ptr [rbp - 0x40]
    r9 = v3700;

    // 0x141151243: sete r10b
    r10 = t37;

    // 0x141151247: mov r12, r10
    r12 = v5734;

    // 0x141151254: mov rbx, r13
    rbx = v5555;

    // 0x141151257: xor rbx, r10
    rbx = t38;

    // 0x14115125a: imul rbx, r10
    rbx = t39;

    // 0x14115125e: mov rcx, rbx
    rcx = v5749;

    // 0x141151261: shr rcx, 0x3c
    rcx = t40;

    // 0x141151265: mov r13, rbx
    r13 = v5749;

    // 0x141151268: shr r13, 0x20
    r13 = t41;

    // 0x14115126c: shr r13, cl
    r13 = t42;

    // 0x141151279: mov r9, qword ptr [rbp - 0x60]
    r9 = v3940;

    // 0x141151284: xor r13, rbx
    r13 = t43;

    // 0x141151287: imul r13, r10
    r13 = t44;

    // 0x14115128b: xor r13, r15
    r13 = t45;

    // 0x141151292: mov rcx, r13
    rcx = v5802;

    // 0x141151295: sub rcx, rsi
    rcx = v5820;

    // 0x141151298: sub rcx, rdi
    rcx = v5822;

    // 0x14115129b: sub rcx, rdx
    rcx = v5830;

    // 0x14115129e: sub rcx, r14
    rcx = v5838;

    // 0x1411512ab: add rdx, rcx
    rdx = t46;

    // 0x1411512ae: add r8, qword ptr [rbp - 0x88]
    r8 = v3366;

    // 0x1411512b5: add r8, r14
    r8 = v5864;

    // 0x1411512c5: mov rdi, rax
    rdi = v5882;

    // 0x1411512c8: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4225;

    // 0x1411512d4: mov rax, r11
    rax = v5706;

    // 0x1411512de: mov rbx, r12
    rbx = v5784;

    // 0x1411512e5: add rdi, rdx
    rdi = v5890;

    // 0x1411512ec: sub rax, r9
    rax = v5913;

    // 0x1411512f7: add rax, r9
    rax = v5782;

    // 0x141151307: mov r11, rsi
    r11 = v5892;

    // 0x14115130a: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3588;

    // 0x141151311: sub rsi, rax
    rsi = v5987;

    // 0x141151321: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3379;

    // 0x141151325: imul rcx, rdi
    rcx = t47;

    // 0x141151329: sub rcx, rax
    rcx = v6009;

    // 0x14115132c: mov r8, qword ptr [rbp - 0x20]
    r8 = v4796;

    // 0x141151334: sub rsi, rcx
    rsi = v5997;

    // 0x14115134e: mov rsi, rdi
    rsi = v6007;

    // 0x141151351: imul r13, rdi
    r13 = t48;

    // 0x141151355: sub rsi, rax
    rsi = v6047;

    // 0x141151358: sub r13, rax
    r13 = v6049;

    // 0x14115135b: add rax, rcx
    rax = v6023;

    // 0x14115135e: sub rsi, rcx
    rsi = v6053;

    // 0x141151361: sub r13, rcx
    r13 = v6061;

    // 0x141151364: mov r12, qword ptr [rbp - 0x10]
    r12 = v5225;

    // 0x14115136c: add rax, rdx
    rax = v6095;

    // 0x14115136f: sub rsi, rdx
    rsi = v6077;

    // 0x141151372: sub r13, rdx
    r13 = v6085;

    // 0x141151375: mov r14, qword ptr [rbp - 0x18]
    r14 = v5298;

    // 0x14115137d: add rax, rsi
    rax = v6125;

    // 0x141151380: sub r13, rsi
    r13 = v6115;

    // 0x141151383: or rbx, qword ptr [rbp - 8]
    rbx = v5671;

    // 0x14115138b: add r13, rax
    r13 = v6129;

    // 0x14115138e: mov r10, qword ptr [rbp - 0x48]
    r10 = v2886;

    // 0x141151392: mov rsi, r10
    rsi = v6164;

    // 0x1411513a3: mov rax, rsi
    rax = v6168;

    // 0x1411513a9: mov rcx, rax
    rcx = v6179;

    // 0x1411513b9: mov r11, qword ptr [rbp - 0x80]
    r11 = v3392;

    // 0x1411513bd: sub r11, r9
    r11 = v6202;

    // 0x1411513cd: mov r15, qword ptr [rbp - 0x50]
    r15 = v3275;

    // 0x1411513d1: or r15, rax
    r15 = v6232;

    // 0x1411513d4: or r15, r8
    r15 = v6234;

    // 0x1411513f1: imul r15, r11
    r15 = v6204;

    // 0x1411513f5: add rax, rcx
    rax = v6184;

    // 0x141151404: lea rcx, [rax + rdi]
    rcx = v6284;

    // 0x14115140b: add rdi, rdi
    rdi = v6288;

    // 0x14115140e: mov rsi, rcx
    rsi = v6286;

    // 0x141151411: sub rcx, rdi
    rcx = v6286;

    // 0x141151414: mov rdi, rax
    rdi = v6268;

    // 0x14115142a: mov r8, rax
    r8 = v6268;

    // 0x14115145a: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4157;

    // 0x14115145e: mov r8, qword ptr [rbp - 0xd0]
    r8 = v4327;

    // 0x141151475: sub rcx, r9
    rcx = v6354;

    // 0x14115147b: lea rax, [r15 + r9]
    rax = v6264;

    // 0x14115147f: sub rcx, r15
    rcx = t49;

    // 0x141151482: mov rdx, r11
    rdx = v6204;

    // 0x14115148c: add rax, rcx
    rax = v6471;

    // 0x14115148f: sub rdx, rcx
    rdx = v6483;

    // 0x141151499: mov rcx, rbx
    rcx = v6145;

    // 0x14115149c: or rcx, r14
    rcx = v6123;

    // 0x1411514a7: add rdx, rax
    rdx = v6495;

    // 0x1411514b8: mov rsi, r10
    rsi = v6164;

    // 0x1411514bb: xor rsi, rax
    rsi = v6565;

    // 0x1411514c2: mov rcx, rsi
    rcx = v6576;

    // 0x1411514c9: mov rdx, rsi
    rdx = v6576;

    // 0x1411514dd: xor r10, rdi
    r10 = v6605;

    // 0x1411514e4: mov rcx, r10
    rcx = v6614;

    // 0x1411514eb: mov r9, r10
    r9 = v6614;

    // 0x141151521: mov rsi, rax
    rsi = v6674;

    // 0x141151532: add rax, qword ptr [rbp - 0x78]
    rax = t50;

    // 0x141151536: add rax, rcx
    rax = t51;

    // 0x141151539: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3175;

    // 0x141151540: or rcx, qword ptr [rbp - 0x28]
    rcx = v2962;

    // 0x141151544: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3071;

    // 0x14115154b: or rdx, rcx
    rdx = v6720;

    // 0x14115154e: or r14, qword ptr [rbp - 0x38]
    r14 = v5784;

    // 0x141151556: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3275;

    // 0x14115155a: or rcx, r14
    rcx = v6754;

    // 0x141151561: or rdx, qword ptr [rbp - 8]
    rdx = v5671;

    // 0x141151565: or rdx, r12
    rdx = v6093;

    // 0x141151568: or rdx, rcx
    rdx = v6756;

    // 0x14115156b: imul rdx, rax
    rdx = v6710;

    // 0x14115158a: add r12, rdx
    r12 = v6795;

    // 0x141151597: mov rax, qword ptr [rbp - 0x90]
    rax = v3588;

    // 0x1411515a6: add r15, rax
    r15 = v6825;

    // 0x1411515a9: mov r14, qword ptr [rbp - 0xc0]
    r14 = v5706;

    // 0x1411515b3: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3459;

    // 0x1411515ba: or eax, edx
    rax = t52;

    // 0x1411515bc: lea r9d, [r14 + rdx]
    r9 = t53;

    // 0x1411515c0: mov edi, r9d
    rdi = t53;

    // 0x1411515cb: mov ecx, edx
    rcx = t54;

    // 0x1411515cd: and ecx, esi
    rcx = t55;

    // 0x1411515cf: and edi, esi
    rdi = t56;

    // 0x1411515d4: mov rax, rdx
    rax = v6847;

    // 0x1411515d7: mov rbx, rdx
    rbx = v6847;

    // 0x1411515da: shr rax, 0x1d
    rax = t57;

    // 0x1411515de: mov r11d, eax
    r11 = t58;

    // 0x1411515e1: and r11d, esi
    r11 = t59;

    // 0x1411515e4: mov r10, r14
    r10 = v6843;

    // 0x1411515eb: lea r8d, [r10 + rax]
    r8 = t60;

    // 0x1411515ef: or eax, r10d
    rax = t61;

    // 0x1411515fe: seta cl
    rcx = t62;

    // 0x141151601: add r8d, edx
    r8 = t60;

    // 0x141151604: mov edi, r8d
    rdi = t60;

    // 0x141151607: and edi, esi
    rdi = t63;

    // 0x14115160c: sub r8d, ecx
    r8 = t64;

    // 0x14115160f: and esi, r8d
    rsi = t65;

    // 0x141151612: shl r8, 0x1d
    r8 = t66;

    // 0x141151616: or r9, r8
    r9 = v7017;

    // 0x14115161d: mov r8, rbx
    r8 = v6900;

    // 0x141151620: shr r8, 0x3a
    r8 = t67;

    // 0x141151627: or bl, r8b
    rbx = t68;

    // 0x14115162d: seta r11b
    r11 = t69;

    // 0x141151647: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v2792;

    // 0x14115164e: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5937;

    // 0x141151659: mov rsi, qword ptr [rbp - 0x80]
    rsi = v6546;

    // 0x141151665: seta sil
    rsi = t70;

    // 0x141151670: mov r12, rdi
    r12 = v7105;

    // 0x141151673: add eax, ecx
    rax = t71;

    // 0x141151675: neg eax
    rax = t72;

    // 0x14115167c: sete al
    rax = t73;

    // 0x14115167f: add r14b, r8b
    r14 = t68;

    // 0x141151682: add r14b, dl
    r14 = t68;

    // 0x141151685: and cl, al
    rcx = t74;

    // 0x141151687: or cl, sil
    rcx = t75;

    // 0x14115168a: add cl, bl
    rcx = t76;

    // 0x14115168c: sub r14b, cl
    r14 = t77;

    // 0x141151699: and rax, r9
    rax = t78;

    // 0x14115169c: movzx ecx, r14b
    rcx = t79;

    // 0x1411516a0: shl rcx, 0x3a
    rcx = t80;

    // 0x1411516a4: or rax, rcx
    rax = t81;

    // 0x1411516a7: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v6214;

    // 0x1411516ae: or rcx, qword ptr [rbp - 8]
    rcx = v5671;

    // 0x1411516b2: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5225;

    // 0x1411516b6: or rcx, rdi
    rcx = v7279;

    // 0x1411516b9: mov rbx, qword ptr [rbp - 0x20]
    rbx = v4796;

    // 0x1411516bd: or rcx, rbx
    rcx = v7288;

    // 0x1411516c0: or rcx, qword ptr [rbp - 0x50]
    rcx = v6756;

    // 0x1411516c4: mov rdx, rcx
    rdx = v7297;

    // 0x1411516c7: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3433;

    // 0x1411516ce: sub rcx, rax
    rcx = t82;

    // 0x1411516d1: imul rcx, rdx
    rcx = v7308;

    // 0x1411516d5: add rcx, rax
    rcx = t83;

    // 0x1411516e0: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2886;

    // 0x1411516e4: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3526;

    // 0x1411516eb: sub rcx, rsi
    rcx = v7341;

    // 0x1411516ee: mov r13, qword ptr [rbp - 0x98]
    r13 = v4776;

    // 0x141151707: sub rax, rcx
    rax = v7359;

    // 0x14115170e: add rax, rcx
    rax = v7353;

    // 0x14115172c: mov r8, rsi
    r8 = v7339;

    // 0x141151736: mov rsi, rax
    rsi = v7406;

    // 0x141151739: sub rsi, r8
    rsi = v7414;

    // 0x14115173c: add rdx, rsi
    rdx = v7394;

    // 0x141151743: mov r14, rdi
    r14 = v7279;

    // 0x141151746: add rcx, rdx
    rcx = v7432;

    // 0x141151749: sub rax, rdx
    rax = v7406;

    // 0x141151751: add rax, rcx
    rax = v7438;

    // 0x14115175c: mov r10, qword ptr [rbp - 0xf8]
    r10 = v4516;

    // 0x141151778: mov r9, qword ptr [rbp - 0x128]
    r9 = v3446;

    // 0x14115177f: imul rdi, r9
    rdi = t84;

    // 0x141151783: mov r11, qword ptr [rbp - 0xe8]
    r11 = v4722;

    // 0x14115178a: mov rax, r11
    rax = v7496;

    // 0x14115178d: or rax, r13
    rax = v7498;

    // 0x141151793: imul rax, r9
    rax = v7490;

    // 0x1411517a1: mov rsi, rax
    rsi = v7514;

    // 0x1411517a4: imul rsi, rcx
    rsi = t85;

    // 0x1411517a8: add rsi, rdi
    rsi = t86;

    // 0x1411517be: imul r8, r9
    r8 = t87;

    // 0x1411517c2: add rdi, r8
    rdi = t88;

    // 0x1411517c5: imul rax, rdx
    rax = t89;

    // 0x1411517d3: add rdx, rdi
    rdx = t90;

    // 0x1411517d6: imul r9, rcx
    r9 = t91;

    // 0x1411517da: add rdx, rax
    rdx = t92;

    // 0x1411517dd: add r9, rax
    r9 = t93;

    // 0x1411517e4: add rsi, rdx
    rsi = v7526;

    // 0x1411517e7: sub r9, rdx
    r9 = v7580;

    // 0x1411517ea: mov rax, qword ptr [rbp - 0x118]
    rax = v4465;

    // 0x1411517f1: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4865;

    // 0x14115180c: add rdx, rax
    rdx = v7608;

    // 0x14115180f: mov rax, rdx
    rax = v7634;

    // 0x141151815: mov rcx, rax
    rcx = v7644;

    // 0x141151831: sub rax, r8
    rax = v7644;

    // 0x141151841: mov rax, qword ptr [rbp - 8]
    rax = v5671;

    // 0x141151849: or rax, r14
    rax = v7436;

    // 0x14115184c: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6736;

    // 0x141151850: mov rcx, rdi
    rcx = v7707;

    // 0x141151853: or rcx, rax
    rcx = v7700;

    // 0x14115185a: add r9, rsi
    r9 = v7592;

    // 0x141151865: mov r9, r10
    r9 = v7479;

    // 0x141151868: or r9, r11
    r9 = v7741;

    // 0x14115186b: or rax, r13
    rax = v7351;

    // 0x14115186e: or r9, rax
    r9 = v7743;

    // 0x141151871: or r9, rbx
    r9 = v7757;

    // 0x141151874: or r9, rdi
    r9 = v7764;

    // 0x141151881: imul rsi, r9
    rsi = v7778;

    // 0x141151885: mov r10, r9
    r10 = v7771;

    // 0x141151895: imul r9, qword ptr [rbp - 0xa8]
    r9 = v3459;

    // 0x1411518af: imul rsi, r10
    rsi = v7811;

    // 0x1411518c0: mov r14, qword ptr [rbp - 0x138]
    r14 = v3472;

    // 0x1411518c7: imul r9, r14
    r9 = v7827;

    // 0x1411518d3: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2886;

    // 0x1411518d9: mov r9, qword ptr [rbp - 0xa0]
    r9 = v4739;

    // 0x141151900: sub r11, rsi
    r11 = v7862;

    // 0x141151903: mov r9, rdi
    r9 = v7844;

    // 0x141151906: add r9, r11
    r9 = v7866;

    // 0x14115190d: mov rdi, rbx
    rdi = v7288;

    // 0x141151910: or rcx, rbx
    rcx = v7288;

    // 0x141151913: mov rbx, qword ptr [rbp - 0x140]
    rbx = v3485;

    // 0x14115191a: add r11, rbx
    r11 = v7897;

    // 0x14115191d: sub r11, r9
    r11 = v7899;

    // 0x141151924: add r10, rsi
    r10 = v7846;

    // 0x141151927: add r10, r9
    r10 = v7884;

    // 0x14115192a: add r10, r11
    r10 = v7915;

    // 0x141151935: or rax, rdi
    rax = v7888;

    // 0x141151938: or rax, qword ptr [rbp - 0x28]
    rax = v6736;

    // 0x14115193c: mov rcx, qword ptr [rbp - 0x148]
    rcx = v3498;

    // 0x141151943: sub rcx, rbx
    rcx = t94;

    // 0x14115194a: add rax, rbx
    rax = v7897;

    // 0x141151955: mov rax, qword ptr [rbp - 0x78]
    rax = v3418;

    // 0x141151959: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v5721;

    // 0x141151960: sub rcx, rax
    rcx = t95;

    // 0x141151967: add rcx, rax
    rcx = v8001;

    // 0x141151974: mov r10, qword ptr [rbp - 0x150]
    r10 = v3511;

    // 0x14115197b: imul rax, r10
    rax = t96;

    // 0x14115197f: sub rax, rcx
    rax = t97;

    // 0x141151986: sub r14, rcx
    r14 = t98;

    // 0x141151989: sub r10, rcx
    r10 = t99;

    // 0x14115198c: add rcx, rax
    rcx = v8017;

    // 0x14115198f: sub r14, rax
    r14 = v8045;

    // 0x141151992: sub r10, rax
    r10 = v8053;

    // 0x141151995: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5225;

    // 0x14115199d: add rcx, r14
    rcx = v8061;

    // 0x1411519a0: sub r10, r14
    r10 = v8077;

    // 0x1411519a8: add r10, rcx
    r10 = v8091;

    // 0x1411519b3: mov rax, qword ptr [rbp - 0x60]
    rax = v5802;

    // 0x1411519b7: sub rax, rdx
    rax = t100;

    // 0x1411519ba: sub rax, r8
    rax = v8132;

    // 0x1411519bd: sub rax, r15
    rax = v8140;

    // 0x1411519c0: mov rcx, rax
    rcx = v8148;

    // 0x1411519cd: add rax, rcx
    rax = t101;

    // 0x1411519d5: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3366;

    // 0x1411519df: add rdx, r8
    rdx = v8174;

    // 0x1411519e2: add rdx, r15
    rdx = v8182;

    // 0x1411519f2: add rcx, rax
    rcx = v8200;

    // 0x141151a18: mov rax, qword ptr [rbp - 0xa0]
    rax = v4739;

    // 0x141151a35: add rcx, rdx
    rcx = v8264;

    // 0x141151a4a: sub rdx, rcx
    rdx = v8249;

    // 0x141151a4d: add rsi, rdx
    rsi = v8278;

    // 0x141151a54: sub rdx, rsi
    rdx = v8284;

    // 0x141151a61: add rdi, rdx
    rdi = v8312;

    // 0x141151a68: sub rdx, rdi
    rdx = v8304;

    // 0x141151a75: add r8, rdx
    r8 = v8334;

    // 0x141151a7d: sub rdx, r8
    rdx = v8326;

    // 0x141151a8a: add r9, rdx
    r9 = v8356;

    // 0x141151a95: add rax, qword ptr [rbp - 0x130]
    rax = v3686;

    // 0x141151a9c: add rax, rcx
    rax = v8370;

    // 0x141151a9f: add rax, rsi
    rax = v8378;

    // 0x141151aa2: add rax, rdi
    rax = v8386;

    // 0x141151aa5: add rax, r8
    rax = v8394;

    // 0x141151aa8: add rax, r9
    rax = v8402;

    // 0x141151ac3: pop rbp
    rbp = v2057;

    // 0x1403fd292: mov rsp, r12
    rsp = v7168;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6156;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7131;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6815;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7320;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7458;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7722;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7796;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7829;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7935;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7982;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8111;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401df0d0: mov rax, rcx
    rax = v8462;

    // 0x1401df0d3: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x1401df0dd: mov r9, rcx
    r9 = v8462;

    // 0x1401df0e0: imul r9, r8
    r9 = 0x0;

    // 0x1401df0e4: mov r10, r9
    r10 = v8578;

    // 0x1401df0eb: mov rcx, r9
    rcx = v8578;

    // 0x1401df0f5: xor r10, r9
    r10 = v8600;

    // 0x1401df0fc: xor r10, rax
    r10 = v8614;

    // 0x1401df0ff: mov bl, byte ptr [rdx + 8]
    rbx = 0x0;

    // 0x1401df102: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x1401df123: xor rcx, rax
    rcx = v8635;

    // 0x1401df126: xor rcx, rdx
    rcx = v8637;

    // 0x1401df133: imul rax, r10
    rax = 0x0;

    // 0x1401df13e: sub rdx, rax
    rdx = v8657;

    // 0x1401df141: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t102;
    *(uint8_t*)0x7fff001fee4e = t103;
    *(uint8_t*)0x7fff001fee4d = t104;
    *(uint8_t*)0x7fff001fee4c = t105;
    *(uint8_t*)0x7fff001fee4b = t106;
    *(uint8_t*)0x7fff001fee4a = t107;
    *(uint8_t*)0x7fff001fee49 = t108;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint8_t*)0x7fff001fee58 = 0x0;
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint8_t*)0x7fff001fee68 = 0x0;
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t109;
    *(uint8_t*)0x7fff001fee76 = t110;
    *(uint8_t*)0x7fff001fee75 = t111;
    *(uint8_t*)0x7fff001fee74 = t112;
    *(uint8_t*)0x7fff001fee73 = t113;
    *(uint8_t*)0x7fff001fee72 = t114;
    *(uint8_t*)0x7fff001fee71 = t115;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint8_t*)0x7fff001fee80 = 0x0;
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t116;
    *(uint8_t*)0x7fff001fee96 = t117;
    *(uint8_t*)0x7fff001fee95 = t118;
    *(uint8_t*)0x7fff001fee94 = t119;
    *(uint8_t*)0x7fff001fee93 = t120;
    *(uint8_t*)0x7fff001fee92 = t121;
    *(uint8_t*)0x7fff001fee91 = t122;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint8_t*)0x7fff001feea0 = 0x0;
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint8_t*)0x7fff001feeb0 = 0x0;
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint8_t*)0x7fff001feec0 = 0x0;
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t123;
    *(uint8_t*)0x7fff001feece = t124;
    *(uint8_t*)0x7fff001feecd = t125;
    *(uint8_t*)0x7fff001feecc = t126;
    *(uint8_t*)0x7fff001feecb = t127;
    *(uint8_t*)0x7fff001feeca = t128;
    *(uint8_t*)0x7fff001feec9 = t129;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint8_t*)0x7fff001feee0 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint8_t*)0x7fff001feef8 = 0x0;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t130;
    *(uint8_t*)0x7fff001fee26 = t131;
    *(uint8_t*)0x7fff001fee25 = t132;
    *(uint8_t*)0x7fff001fee24 = t133;
    *(uint8_t*)0x7fff001fee23 = t134;
    *(uint8_t*)0x7fff001fee22 = t135;
    *(uint8_t*)0x7fff001fee21 = t136;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint8_t*)0x7fff001fef10 = 0x0;
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint8_t*)0x7fff001fef20 = 0x0;
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t137;
    *(uint8_t*)0x7fff001fef2e = t138;
    *(uint8_t*)0x7fff001fef2d = t139;
    *(uint8_t*)0x7fff001fef2c = t140;
    *(uint8_t*)0x7fff001fef2b = t141;
    *(uint8_t*)0x7fff001fef2a = t142;
    *(uint8_t*)0x7fff001fef29 = t143;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t144;
    *(uint8_t*)0x7fff001fef3e = t145;
    *(uint8_t*)0x7fff001fef3d = t146;
    *(uint8_t*)0x7fff001fef3c = t147;
    *(uint8_t*)0x7fff001fef3b = t148;
    *(uint8_t*)0x7fff001fef3a = t149;
    *(uint8_t*)0x7fff001fef39 = t150;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t151;
    *(uint8_t*)0x7fff001fef46 = t152;
    *(uint8_t*)0x7fff001fef45 = t153;
    *(uint8_t*)0x7fff001fef44 = t154;
    *(uint8_t*)0x7fff001fef43 = t155;
    *(uint8_t*)0x7fff001fef42 = t156;
    *(uint8_t*)0x7fff001fef41 = t157;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint8_t*)0x7fff001fef58 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t158;
    *(uint8_t*)0x7fff001fef66 = t159;
    *(uint8_t*)0x7fff001fef65 = t160;
    *(uint8_t*)0x7fff001fef64 = t161;
    *(uint8_t*)0x7fff001fef63 = t162;
    *(uint8_t*)0x7fff001fef62 = t163;
    *(uint8_t*)0x7fff001fef61 = t164;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint8_t*)0x7fff001fef78 = 0x0;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint8_t*)0x7fff001fef88 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t165;
    *(uint8_t*)0x7fff001fef96 = t166;
    *(uint8_t*)0x7fff001fef95 = t167;
    *(uint8_t*)0x7fff001fef94 = t168;
    *(uint8_t*)0x7fff001fef93 = t169;
    *(uint8_t*)0x7fff001fef92 = t170;
    *(uint8_t*)0x7fff001fef91 = t171;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t172;
    *(uint8_t*)0x7fff001fef9e = t173;
    *(uint8_t*)0x7fff001fef9d = t174;
    *(uint8_t*)0x7fff001fef9c = t175;
    *(uint8_t*)0x7fff001fef9b = t176;
    *(uint8_t*)0x7fff001fef9a = t177;
    *(uint8_t*)0x7fff001fef99 = t178;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa8 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t179;
    *(uint8_t*)0x7fff001fefb6 = t180;
    *(uint8_t*)0x7fff001fefb5 = t181;
    *(uint8_t*)0x7fff001fefb4 = t182;
    *(uint8_t*)0x7fff001fefb3 = t183;
    *(uint8_t*)0x7fff001fefb2 = t184;
    *(uint8_t*)0x7fff001fefb1 = t185;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefc0 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint8_t*)0x7fff001fefd0 = 0x0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1404010bd: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1421da203: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1421da214: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141150880: push rbp
    *(uint8_t*)0x7fff001fee37 = t158;
    *(uint8_t*)0x7fff001fee36 = t159;
    *(uint8_t*)0x7fff001fee35 = t160;
    *(uint8_t*)0x7fff001fee34 = t161;
    *(uint8_t*)0x7fff001fee33 = t162;
    *(uint8_t*)0x7fff001fee32 = t163;
    *(uint8_t*)0x7fff001fee31 = t164;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141150943: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v2962;

    // 0x141150954: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v2886;

    // 0x14115097a: mov qword ptr [rbp - 8], r15
    *(uint64_t*)0x7fff001fee28 = v2924;

    // 0x141150990: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3071;

    // 0x1411509db: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411509e2: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3175;

    // 0x141150a0e: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xeef12eebd281e288;

    // 0x141150a25: cmp rbx, r10
    *(bytes<0>*)<sym> = 0xf86de21d16f4b260;

    // 0x141150a2c: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v3245;

    // 0x141150a3d: cmp rbx, r9
    *(bytes<0>*)<sym> = 0xf86de21d16f4b25f;

    // 0x141150a44: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v3275;

    // 0x141150a71: mov qword ptr [rbp - 0xe0], r13
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v2792;

    // 0x141150a7c: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0xc4;
    *(uint8_t*)0x7fff001fedae = 0x46;
    *(uint8_t*)0x7fff001fedad = 0xde;
    *(uint8_t*)0x7fff001fedac = 0x68;
    *(uint8_t*)0x7fff001fedab = 0x4f;
    *(uint8_t*)0x7fff001fedaa = 0x76;
    *(uint8_t*)0x7fff001feda9 = 0xb2;
    *(uint64_t*)0x7fff001feda8 = v3366;

    // 0x141150a87: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t186;
    *(uint8_t*)0x7fff001fee06 = t187;
    *(uint8_t*)0x7fff001fee05 = t188;
    *(uint8_t*)0x7fff001fee04 = t189;
    *(uint8_t*)0x7fff001fee03 = t190;
    *(uint8_t*)0x7fff001fee02 = t191;
    *(uint8_t*)0x7fff001fee01 = t192;
    *(uint64_t*)0x7fff001fee00 = v3379;

    // 0x141150a8f: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t193;
    *(uint8_t*)0x7fff001fedb6 = t194;
    *(uint8_t*)0x7fff001fedb5 = t195;
    *(uint8_t*)0x7fff001fedb4 = t196;
    *(uint8_t*)0x7fff001fedb3 = t197;
    *(uint8_t*)0x7fff001fedb2 = t198;
    *(uint8_t*)0x7fff001fedb1 = t199;
    *(uint64_t*)0x7fff001fedb0 = v3392;

    // 0x141150a97: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3405;

    // 0x141150a9f: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t200;
    *(uint8_t*)0x7fff001fedbe = t201;
    *(uint8_t*)0x7fff001fedbd = t202;
    *(uint8_t*)0x7fff001fedbc = t203;
    *(uint8_t*)0x7fff001fedbb = t204;
    *(uint8_t*)0x7fff001fedba = t205;
    *(uint8_t*)0x7fff001fedb9 = t206;
    *(uint64_t*)0x7fff001fedb8 = v3418;

    // 0x141150ab1: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t207;
    *(uint8_t*)0x7fff001fed16 = t208;
    *(uint8_t*)0x7fff001fed15 = t209;
    *(uint8_t*)0x7fff001fed14 = t210;
    *(uint8_t*)0x7fff001fed13 = t211;
    *(uint8_t*)0x7fff001fed12 = t212;
    *(uint8_t*)0x7fff001fed11 = t213;
    *(uint64_t*)0x7fff001fed10 = v3433;

    // 0x141150abf: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = t214;
    *(uint8_t*)0x7fff001fed0e = t215;
    *(uint8_t*)0x7fff001fed0d = t216;
    *(uint8_t*)0x7fff001fed0c = t217;
    *(uint8_t*)0x7fff001fed0b = t218;
    *(uint8_t*)0x7fff001fed0a = t219;
    *(uint8_t*)0x7fff001fed09 = t220;
    *(uint64_t*)0x7fff001fed08 = v3446;

    // 0x141150acd: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t221;
    *(uint8_t*)0x7fff001fed8e = t222;
    *(uint8_t*)0x7fff001fed8d = t223;
    *(uint8_t*)0x7fff001fed8c = t224;
    *(uint8_t*)0x7fff001fed8b = t225;
    *(uint8_t*)0x7fff001fed8a = t226;
    *(uint8_t*)0x7fff001fed89 = t227;
    *(uint64_t*)0x7fff001fed88 = v3459;

    // 0x141150adb: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = t228;
    *(uint8_t*)0x7fff001fecfe = t229;
    *(uint8_t*)0x7fff001fecfd = t230;
    *(uint8_t*)0x7fff001fecfc = t231;
    *(uint8_t*)0x7fff001fecfb = t232;
    *(uint8_t*)0x7fff001fecfa = t233;
    *(uint8_t*)0x7fff001fecf9 = t234;
    *(uint64_t*)0x7fff001fecf8 = v3472;

    // 0x141150ae9: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = t235;
    *(uint8_t*)0x7fff001fecf6 = t236;
    *(uint8_t*)0x7fff001fecf5 = t237;
    *(uint8_t*)0x7fff001fecf4 = t238;
    *(uint8_t*)0x7fff001fecf3 = t239;
    *(uint8_t*)0x7fff001fecf2 = t240;
    *(uint8_t*)0x7fff001fecf1 = t241;
    *(uint64_t*)0x7fff001fecf0 = v3485;

    // 0x141150af7: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = t242;
    *(uint8_t*)0x7fff001fecee = t243;
    *(uint8_t*)0x7fff001feced = t244;
    *(uint8_t*)0x7fff001fecec = t245;
    *(uint8_t*)0x7fff001feceb = t246;
    *(uint8_t*)0x7fff001fecea = t247;
    *(uint8_t*)0x7fff001fece9 = t248;
    *(uint64_t*)0x7fff001fece8 = v3498;

    // 0x141150b05: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = t249;
    *(uint8_t*)0x7fff001fece6 = t250;
    *(uint8_t*)0x7fff001fece5 = t251;
    *(uint8_t*)0x7fff001fece4 = t252;
    *(uint8_t*)0x7fff001fece3 = t253;
    *(uint8_t*)0x7fff001fece2 = t254;
    *(uint8_t*)0x7fff001fece1 = t255;
    *(uint64_t*)0x7fff001fece0 = v3511;

    // 0x141150b19: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3526;

    // 0x141150b58: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3602;

    // 0x141150b9a: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3700;

    // 0x141150bcc: mov qword ptr [rbp - 0x130], r14
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x40;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x3d;
    *(uint64_t*)0x7fff001fed00 = v3686;

    // 0x141150c3e: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xf0;
    *(uint64_t*)0x7fff001feda0 = v3588;

    // 0x141150c52: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3940;

    // 0x141150cc0: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v3341;

    // 0x141150cd1: cmp r12, rdx
    *(bytes<0>*)<sym> = 0xc472f91347c9a0c2;

    // 0x141150cd8: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v4090;

    // 0x141150cff: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4157;

    // 0x141150d9a: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x1d;
    *(uint8_t*)0x7fff001fed61 = 0xf0;
    *(uint64_t*)0x7fff001fed60 = v4327;

    // 0x141150e0c: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = 0x23;
    *(uint8_t*)0x7fff001fed1e = 0x79;
    *(uint8_t*)0x7fff001fed1d = 0xfc;
    *(uint8_t*)0x7fff001fed1c = 0x7c;
    *(uint8_t*)0x7fff001fed1b = 0x3;
    *(uint8_t*)0x7fff001fed1a = 0xfc;
    *(uint8_t*)0x7fff001fed19 = 0x52;
    *(uint64_t*)0x7fff001fed18 = v4465;

    // 0x141150e35: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4516;

    // 0x141150e79: mov dword ptr [rcx + r10], r9d
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint8_t*)0x7fff001fecd0 = 0x0;
    *(uint32_t*)0x7fff001fecd0 = 0x0;

    // 0x141150e9a: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4618;

    // 0x141150ee5: cmp r14, rax
    *(bytes<0>*)<sym> = 0xa29a63ec223b8a5b;

    // 0x141150eeb: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4722;

    // 0x141150eff: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4739;

    // 0x141150f09: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x64;
    *(uint8_t*)0x7fff001fedc6 = 0x29;
    *(uint8_t*)0x7fff001fedc5 = 0x32;
    *(uint8_t*)0x7fff001fedc4 = 0xc2;
    *(uint8_t*)0x7fff001fedc3 = 0x70;
    *(uint8_t*)0x7fff001fedc2 = 0x7a;
    *(uint8_t*)0x7fff001fedc1 = 0x2;
    *(uint64_t*)0x7fff001fedc0 = v4225;

    // 0x141150f18: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4776;

    // 0x141150f22: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4796;

    // 0x141150f59: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = 0x77;
    *(uint8_t*)0x7fff001fed36 = 0x34;
    *(uint8_t*)0x7fff001fed35 = 0xbd;
    *(uint8_t*)0x7fff001fed34 = 0xe1;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0xd2;
    *(uint8_t*)0x7fff001fed31 = 0xe3;
    *(uint64_t*)0x7fff001fed30 = v4865;

    // 0x141151094: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5225;

    // 0x1411510ce: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5298;

    // 0x1411510dc: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0xe5;
    *(uint8_t*)0x7fff001fedce = 0x2b;
    *(uint8_t*)0x7fff001fedcd = 0x8c;
    *(uint8_t*)0x7fff001fedcc = 0x91;
    *(uint8_t*)0x7fff001fedcb = 0x8c;
    *(uint8_t*)0x7fff001fedca = 0xd;
    *(uint8_t*)0x7fff001fedc9 = 0x3b;
    *(uint64_t*)0x7fff001fedc8 = v5327;

    // 0x141151207: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5671;

    // 0x141151227: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5706;

    // 0x14115123c: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5721;

    // 0x14115128e: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = t256;
    *(uint8_t*)0x7fff001fedd6 = t257;
    *(uint8_t*)0x7fff001fedd5 = t258;
    *(uint8_t*)0x7fff001fedd4 = t259;
    *(uint8_t*)0x7fff001fedd3 = t260;
    *(uint8_t*)0x7fff001fedd2 = t261;
    *(uint8_t*)0x7fff001fedd1 = t262;
    *(uint64_t*)0x7fff001fedd0 = v5802;

    // 0x1411512e1: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5784;

    // 0x1411512e8: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0xb6;
    *(uint8_t*)0x7fff001fedf6 = 0x1;
    *(uint8_t*)0x7fff001fedf5 = 0xe9;
    *(uint8_t*)0x7fff001fedf4 = 0x7e;
    *(uint8_t*)0x7fff001fedf3 = 0x8d;
    *(uint8_t*)0x7fff001fedf2 = 0x5f;
    *(uint8_t*)0x7fff001fedf1 = 0xef;
    *(uint64_t*)0x7fff001fedf0 = v5937;

    // 0x1411513c6: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6214;

    // 0x141151441: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14115144a: cmp rsi, r8
    *(bytes<0>*)<sym> = v6347;

    // 0x141151465: mov qword ptr [rax + rsi], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1d;
    *(uint8_t*)0x7fff001ff009 = 0xf0;
    *(uint64_t*)0x7fff001ff008 = v6419;

    // 0x141151492: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6145;

    // 0x14115149f: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6524;

    // 0x1411514aa: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t263;
    *(uint8_t*)0x7fff001fedb6 = t264;
    *(uint8_t*)0x7fff001fedb5 = t265;
    *(uint8_t*)0x7fff001fedb4 = t266;
    *(uint8_t*)0x7fff001fedb3 = t267;
    *(uint8_t*)0x7fff001fedb2 = t268;
    *(uint8_t*)0x7fff001fedb1 = t269;
    *(uint64_t*)0x7fff001fedb0 = v6546;

    // 0x141151524: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x89;
    *(uint8_t*)0x7fff001fedde = 0xf7;
    *(uint8_t*)0x7fff001feddd = 0xdb;
    *(uint8_t*)0x7fff001feddc = 0x32;
    *(uint8_t*)0x7fff001feddb = 0x9b;
    *(uint8_t*)0x7fff001fedda = 0xfa;
    *(uint8_t*)0x7fff001fedd9 = 0x5c;
    *(uint64_t*)0x7fff001fedd8 = v6674;

    // 0x141151552: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6736;

    // 0x14115155d: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6756;

    // 0x1411515ba: or eax, edx
    *(bytes<0>*)<sym> = t270;

    // 0x1411515bc: lea r9d, [r14 + rdx]
    *(bytes<0>*)<sym> = t270;

    // 0x1411515cb: mov ecx, edx
    *(bytes<0>*)<sym> = t270;

    // 0x1411515cd: and ecx, esi
    *(bytes<0>*)<sym> = t271;

    // 0x1411515cf: and edi, esi
    *(bytes<0>*)<sym> = t272;

    // 0x1411515de: mov r11d, eax
    *(bytes<0>*)<sym> = t273;

    // 0x1411515e1: and r11d, esi
    *(bytes<0>*)<sym> = t274;

    // 0x1411515eb: lea r8d, [r10 + rax]
    *(bytes<0>*)<sym> = t273;

    // 0x1411515ef: or eax, r10d
    *(bytes<0>*)<sym> = t273;

    // 0x1411515f4: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411515fb: cmp r9d, edi
    *(bytes<0>*)<sym> = t275;

    // 0x141151607: and edi, esi
    *(bytes<0>*)<sym> = t276;

    // 0x14115160c: sub r8d, ecx
    *(bytes<0>*)<sym> = t277;

    // 0x14115160f: and esi, r8d
    *(bytes<0>*)<sym> = t278;

    // 0x14115162a: cmp r11d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141151634: test r10d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141151645: cmp esi, edi
    *(bytes<0>*)<sym> = t279;

    // 0x141151652: mov qword ptr [rdi], rsi
    *(uint8_t*)0x7fff001fee47 = 0xb6;
    *(uint8_t*)0x7fff001fee46 = 0x1;
    *(uint8_t*)0x7fff001fee45 = 0xe9;
    *(uint8_t*)0x7fff001fee44 = 0x7e;
    *(uint8_t*)0x7fff001fee43 = 0x8d;
    *(uint8_t*)0x7fff001fee42 = 0x5f;
    *(uint8_t*)0x7fff001fee41 = 0xef;
    *(uint64_t*)0x7fff001fee40 = v7107;

    // 0x141151655: mov qword ptr [rdi + 8], r13
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6156;

    // 0x14115165d: mov qword ptr [rdi + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t280;
    *(uint8_t*)0x7fff001fee76 = t281;
    *(uint8_t*)0x7fff001fee75 = t282;
    *(uint8_t*)0x7fff001fee74 = t283;
    *(uint8_t*)0x7fff001fee73 = t284;
    *(uint8_t*)0x7fff001fee72 = t285;
    *(uint8_t*)0x7fff001fee71 = t286;
    *(uint64_t*)0x7fff001fee70 = v7131;

    // 0x141151661: mov qword ptr [rdi + 0x50], r12
    *(uint8_t*)0x7fff001fee97 = t287;
    *(uint8_t*)0x7fff001fee96 = t288;
    *(uint8_t*)0x7fff001fee95 = t289;
    *(uint8_t*)0x7fff001fee94 = t290;
    *(uint8_t*)0x7fff001fee93 = t291;
    *(uint8_t*)0x7fff001fee92 = t292;
    *(uint8_t*)0x7fff001fee91 = t293;
    *(uint64_t*)0x7fff001fee90 = v6815;

    // 0x141151669: mov qword ptr [rdi + 0xa8], r15
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v6835;

    // 0x141151673: add eax, ecx
    *(bytes<0>*)<sym> = t294;

    // 0x141151675: neg eax
    *(bytes<0>*)<sym> = t295;

    // 0x141151677: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = t296;

    // 0x14115169c: movzx ecx, r14b
    *(bytes<0>*)<sym> = t297;
    *(bytes<0>*)<sym> = t298;

    // 0x1411516d8: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t299;
    *(uint8_t*)0x7fff001fef2e = t300;
    *(uint8_t*)0x7fff001fef2d = t301;
    *(uint8_t*)0x7fff001fef2c = t302;
    *(uint8_t*)0x7fff001fef2b = t303;
    *(uint8_t*)0x7fff001fef2a = t304;
    *(uint8_t*)0x7fff001fef29 = t305;
    *(uint64_t*)0x7fff001fef28 = v7320;

    // 0x141151754: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7458;

    // 0x14115185d: mov qword ptr [r12 + 0xf8], r9
    *(uint8_t*)0x7fff001fef3f = t306;
    *(uint8_t*)0x7fff001fef3e = t307;
    *(uint8_t*)0x7fff001fef3d = t308;
    *(uint8_t*)0x7fff001fef3c = t309;
    *(uint8_t*)0x7fff001fef3b = t310;
    *(uint8_t*)0x7fff001fef3a = t311;
    *(uint8_t*)0x7fff001fef39 = t312;
    *(uint64_t*)0x7fff001fef38 = v7722;

    // 0x14115189d: mov qword ptr [r12 + 0x100], r9
    *(uint8_t*)0x7fff001fef47 = t313;
    *(uint8_t*)0x7fff001fef46 = t314;
    *(uint8_t*)0x7fff001fef45 = t315;
    *(uint8_t*)0x7fff001fef44 = t316;
    *(uint8_t*)0x7fff001fef43 = t317;
    *(uint8_t*)0x7fff001fef42 = t318;
    *(uint8_t*)0x7fff001fef41 = t319;
    *(uint64_t*)0x7fff001fef40 = v7796;

    // 0x1411518cb: mov qword ptr [r12 + 0x120], r9
    *(uint8_t*)0x7fff001fef67 = t320;
    *(uint8_t*)0x7fff001fef66 = t321;
    *(uint8_t*)0x7fff001fef65 = t322;
    *(uint8_t*)0x7fff001fef64 = t323;
    *(uint8_t*)0x7fff001fef63 = t324;
    *(uint8_t*)0x7fff001fef62 = t325;
    *(uint8_t*)0x7fff001fef61 = t326;
    *(uint64_t*)0x7fff001fef60 = v7829;

    // 0x14115192d: mov qword ptr [r12 + 0x150], r10
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v7935;

    // 0x14115194d: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t327;
    *(uint8_t*)0x7fff001fef9e = t328;
    *(uint8_t*)0x7fff001fef9d = t329;
    *(uint8_t*)0x7fff001fef9c = t330;
    *(uint8_t*)0x7fff001fef9b = t331;
    *(uint8_t*)0x7fff001fef9a = t332;
    *(uint8_t*)0x7fff001fef99 = t333;
    *(uint64_t*)0x7fff001fef98 = v7982;

    // 0x1411519ab: mov qword ptr [r12 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t334;
    *(uint8_t*)0x7fff001fefb6 = t335;
    *(uint8_t*)0x7fff001fefb5 = t336;
    *(uint8_t*)0x7fff001fefb4 = t337;
    *(uint8_t*)0x7fff001fefb3 = t338;
    *(uint8_t*)0x7fff001fefb2 = t339;
    *(uint8_t*)0x7fff001fefb1 = t340;
    *(uint64_t*)0x7fff001fefb0 = v8111;

    // 0x1411519f5: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x40;
    *(uint8_t*)0x7fff001fefde = 0x93;
    *(uint8_t*)0x7fff001fefdd = 0x4f;
    *(uint8_t*)0x7fff001fefdc = 0x8a;
    *(uint8_t*)0x7fff001fefdb = 0xf8;
    *(uint8_t*)0x7fff001fefda = 0xda;
    *(uint8_t*)0x7fff001fefd9 = 0x1d;
    *(uint64_t*)0x7fff001fefd8 = v8208;

    // 0x141151a23: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0xd3;
    *(uint8_t*)0x7fff001fefe6 = 0x78;
    *(uint8_t*)0x7fff001fefe5 = 0x22;
    *(uint8_t*)0x7fff001fefe4 = 0x3f;
    *(uint8_t*)0x7fff001fefe3 = 0x1d;
    *(uint8_t*)0x7fff001fefe2 = 0x2d;
    *(uint8_t*)0x7fff001fefe1 = 0x89;
    *(uint64_t*)0x7fff001fefe0 = v8237;

    // 0x1403fd295: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xd2;
    *(uint64_t*)0x7fff001fee38 = 0x1403fd29a;

    // 0x1403fd2a2: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xd2;
    *(uint64_t*)0x7fff001feff8 = 0x1403fd2a6;

    // 0x1401df0ca: push rsi
    *(uint8_t*)0x7fff001feff7 = t341;
    *(uint8_t*)0x7fff001feff6 = t342;
    *(uint8_t*)0x7fff001feff5 = t343;
    *(uint8_t*)0x7fff001feff4 = t344;
    *(uint8_t*)0x7fff001feff3 = t345;
    *(uint8_t*)0x7fff001feff2 = t346;
    *(uint8_t*)0x7fff001feff1 = t347;
    *(uint64_t*)0x7fff001feff0 = v8482;

    // 0x1401df0cb: push rbx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint64_t*)0x7fff001fefe8 = v8512;

    // 0x1401df141: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1d;
    *(uint8_t*)0x7fff001fefb9 = 0xf1;
    *(uint64_t*)0x7fff001fefb8 = 0x1401df143;

    // 0xeb4008b8af298270: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
