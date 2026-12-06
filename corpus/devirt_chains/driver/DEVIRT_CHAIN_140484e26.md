# Devirtualized pseudocode — chain driver_140484e26

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140484e26` |
| seed | `0x45375a0d5e529bdf` |
| insns_emulated | `3477` |
| expected_insns | `811` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x53a6a03001d25048` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 774 |
| raw mem_writes | 6203 |
| stmts after lifting | 1853 |
| constant-only writes before fold | 1046 |
| constant-only writes after fold  | 1046 |
| byte-stores coalesced | 94 |
| stmts killed by DCE | 520 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.22 |

## Final register state (meta.final_regs)

```
   rax = 0x53a6a03001d23bf0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x53a6a03001d2504a
```

## CSE common sub-expressions

```
    t1 = (v2828 - v2826)
    t2 = (v2843 + v2819)
    t3 = (v2859 + v2851)
    t4 = (v3029 - v2830)
    t5 = (v3031 - v2937)
    t6 = (v3047 + v3039)
    t7 = (v3090 - v3077)
    t8 = (v3106 + v3098)
    t9 = (v2937 + v2830)
   t10 = (v3116 + v3077)
   t11 = (v3914 ^ v3912)
   t12 = (v3916 * v3912)
   t13 = (v3927 >> 0x3c)
   t14 = (v3936 >> 0x20)
   t15 = (v3938 >> (zext<64>(extract<7:0>(v3929)) & 0x3f))
   t16 = (v3945 ^ v3923)
   t17 = (v3960 * v3912)
   t18 = (v3973 ^ v3971)
   t19 = (v3975 * v3971)
   t20 = (v3986 >> 0x3c)
   t21 = (v3995 >> 0x20)
   t22 = (v3997 >> (zext<64>(extract<7:0>(v3988)) & 0x3f))
   t23 = (v4004 ^ v3982)
   t24 = (v4011 * v3971)
   t25 = (v4018 ^ v3967)
   t26 = (v4029 + v4022)
   t27 = (v4041 ^ v4039)
   t28 = (v4043 * v4039)
   t29 = (v4054 >> 0x3c)
   t30 = (v4063 >> 0x20)
   t31 = (v4065 >> (zext<64>(extract<7:0>(v4056)) & 0x3f))
   t32 = (v4072 ^ v4050)
   t33 = (v4079 * v4039)
   t34 = (v4086 ^ v3967)
   t35 = (v4099 ^ v4097)
   t36 = (v4101 * v4097)
   t37 = (v4112 >> 0x3c)
   t38 = (v4121 >> 0x20)
   t39 = (v4123 >> (zext<64>(extract<7:0>(v4114)) & 0x3f))
   t40 = (v4137 ^ v4090)
   t41 = (v4130 ^ v4108)
   t42 = (v4146 * v4097)
   t43 = (v4153 ^ v3967)
   t44 = (v4164 ^ v4157)
   t45 = (v4166 | v4139)
   t46 = concat(0x0, ((v4185 == 1) ? 0x1 : 0x0))
   t47 = (v3285 ^ v4189)
   t48 = (v4191 * v4189)
   t49 = (v4202 >> 0x3c)
   t50 = (v4211 >> 0x20)
   t51 = (v4213 >> (zext<64>(extract<7:0>(v4204)) & 0x3f))
   t52 = (v4220 ^ v4198)
   t53 = (v4227 * v4189)
   t54 = (v4234 ^ v3967)
   t55 = concat(0x0, ((v4260 == 1) ? 0x1 : 0x0))
   t56 = zext<?>(v4319)
   t57 = (v4031 * v4320)
   t58 = (v4509 - v4483)
   t59 = (v4511 + 0x29848)
   t60 = (v4736 - v4728)
   t61 = (v4746 + v4738)
   t62 = (v4772 ^ v4768)
   t63 = (v4774 * v4768)
   t64 = (v4785 >> 0x3c)
   t65 = (v4794 >> 0x20)
   t66 = (v4796 >> (zext<64>(extract<7:0>(v4787)) & 0x3f))
   t67 = (v4812 ^ v4810)
   t68 = (v4814 * v4810)
   t69 = (v4825 >> 0x3c)
   t70 = (v4834 >> 0x20)
   t71 = (v4836 >> (zext<64>(extract<7:0>(v4827)) & 0x3f))
   t72 = (v4803 ^ v4781)
   t73 = (v4850 * v4768)
   t74 = (v4843 ^ v4821)
   t75 = (v4861 * v4810)
   t76 = (v4857 ^ v4868)
   t77 = (v4879 ^ v4872)
   t78 = (v4890 ^ v4888)
   t79 = (v4892 * v4888)
   t80 = (v4903 >> 0x3c)
   t81 = (v4912 >> 0x20)
   t82 = (v4914 >> (zext<64>(extract<7:0>(v4905)) & 0x3f))
   t83 = (v4921 ^ v4899)
   t84 = (v4928 * v4888)
   t85 = (v4935 ^ v4868)
   t86 = (v4946 ^ v4939)
   t87 = (v4968 - v4760)
   t88 = (v4948 | v4881)
   t89 = concat(extract<63:8>(v4881), ((v5000 == 1) ? 0x1 : 0x0))
   t90 = (v5006 ^ v5004)
   t91 = (v5008 * v5004)
   t92 = (v5019 >> 0x3c)
   t93 = (v5028 >> 0x20)
   t94 = (v5030 >> (zext<64>(extract<7:0>(v5021)) & 0x3f))
   t95 = concat(extract<63:8>(v4881), 0x0)
   t96 = (v5037 ^ v5015)
   t97 = (v5051 * v5004)
   t98 = (v5058 ^ v4868)
   t99 = concat(0x0, ((v5084 == 1) ? 0x1 : 0x0))
  t100 = (v5092 ^ v5090)
  t101 = (v5094 * v5090)
  t102 = (v5105 >> 0x3c)
  t103 = (v5114 >> 0x20)
  t104 = (v5116 >> (zext<64>(extract<7:0>(v5107)) & 0x3f))
  t105 = (v5123 ^ v5101)
  t106 = (v5152 * v5090)
  t107 = (v5159 ^ v4868)
  t108 = (v5181 - v4760)
  t109 = (v5241 + v5191)
  t110 = (v5423 - v5415)
  t111 = (v5623 - v4760)
  t112 = (v5657 + v5649)
  t113 = (v5415 + v3216)
  t114 = (v5683 + v5675)
  t115 = (v5720 * v5722)
  t116 = (v5732 & v5728)
  t117 = (v5730 >> 0x24)
  t118 = zext<?>(v5777)
  t119 = (v5754 & v5728)
  t120 = zext<?>(v5801)
  t121 = (v5802 << 0x24)
  t122 = (v5810 | v5786)
  t123 = (v5826 - v5724)
  t124 = (v5828 - v5724)
  t125 = (v5722 - v5858)
  t126 = (v6008 * v6000)
  t127 = (v6025 - v6010)
  t128 = (v2875 + v5858)
  t129 = (v6240 + v6232)
  t130 = (v6288 - v6290)
  t131 = (v6300 + v6292)
  t132 = (v6312 + v6320)
  t133 = (v6343 - v5817)
  t134 = (v6353 + v5817)
  t135 = (v6376 + v6378)
  t136 = (v6000 - v6378)
  t137 = -(v6451)
  t138 = (v6443 - v6451)
  t139 = (v6647 + v5163)
  t140 = (v6810 + v5699)
  t141 = extract<63:56>(v2048)
  t142 = extract<55:48>(v2048)
  t143 = extract<47:40>(v2048)
  t144 = extract<39:32>(v2048)
  t145 = extract<31:24>(v2048)
  t146 = extract<23:16>(v2048)
  t147 = extract<15:8>(v2048)
  t148 = extract<63:56>(v2050)
  t149 = extract<55:48>(v2050)
  t150 = extract<47:40>(v2050)
  t151 = extract<39:32>(v2050)
  t152 = extract<31:24>(v2050)
  t153 = extract<23:16>(v2050)
  t154 = extract<15:8>(v2050)
  t155 = extract<63:56>(v2054)
  t156 = extract<55:48>(v2054)
  t157 = extract<47:40>(v2054)
  t158 = extract<39:32>(v2054)
  t159 = extract<31:24>(v2054)
  t160 = extract<23:16>(v2054)
  t161 = extract<15:8>(v2054)
  t162 = extract<63:56>(v2058)
  t163 = extract<55:48>(v2058)
  t164 = extract<47:40>(v2058)
  t165 = extract<39:32>(v2058)
  t166 = extract<31:24>(v2058)
  t167 = extract<23:16>(v2058)
  t168 = extract<15:8>(v2058)
  t169 = extract<63:56>(v2056)
  t170 = extract<55:48>(v2056)
  t171 = extract<47:40>(v2056)
  t172 = extract<39:32>(v2056)
  t173 = extract<31:24>(v2056)
  t174 = extract<23:16>(v2056)
  t175 = extract<15:8>(v2056)
  t176 = extract<63:56>(v2051)
  t177 = extract<55:48>(v2051)
  t178 = extract<47:40>(v2051)
  t179 = extract<39:32>(v2051)
  t180 = extract<31:24>(v2051)
  t181 = extract<23:16>(v2051)
  t182 = extract<15:8>(v2051)
  t183 = extract<63:56>(v2053)
  t184 = extract<55:48>(v2053)
  t185 = extract<47:40>(v2053)
  t186 = extract<39:32>(v2053)
  t187 = extract<31:24>(v2053)
  t188 = extract<23:16>(v2053)
  t189 = extract<15:8>(v2053)
  t190 = extract<63:56>(v2055)
  t191 = extract<55:48>(v2055)
  t192 = extract<47:40>(v2055)
  t193 = extract<39:32>(v2055)
  t194 = extract<31:24>(v2055)
  t195 = extract<23:16>(v2055)
  t196 = extract<15:8>(v2055)
  t197 = extract<63:56>(v2057)
  t198 = extract<55:48>(v2057)
  t199 = extract<47:40>(v2057)
  t200 = extract<39:32>(v2057)
  t201 = extract<31:24>(v2057)
  t202 = extract<23:16>(v2057)
  t203 = extract<15:8>(v2057)
  t204 = extract<63:56>(v2403)
  t205 = extract<55:48>(v2403)
  t206 = extract<47:40>(v2403)
  t207 = extract<39:32>(v2403)
  t208 = extract<31:24>(v2403)
  t209 = extract<23:16>(v2403)
  t210 = extract<15:8>(v2403)
  t211 = extract<63:56>(v2059)
  t212 = extract<55:48>(v2059)
  t213 = extract<47:40>(v2059)
  t214 = extract<39:32>(v2059)
  t215 = extract<31:24>(v2059)
  t216 = extract<23:16>(v2059)
  t217 = extract<15:8>(v2059)
  t218 = extract<63:56>(v2049)
  t219 = extract<55:48>(v2049)
  t220 = extract<47:40>(v2049)
  t221 = extract<39:32>(v2049)
  t222 = extract<31:24>(v2049)
  t223 = extract<23:16>(v2049)
  t224 = extract<15:8>(v2049)
  t225 = extract<63:56>(v2815)
  t226 = extract<55:48>(v2815)
  t227 = extract<47:40>(v2815)
  t228 = extract<39:32>(v2815)
  t229 = extract<31:24>(v2815)
  t230 = extract<23:16>(v2815)
  t231 = extract<15:8>(v2815)
  t232 = extract<63:56>(v2916)
  t233 = extract<55:48>(v2916)
  t234 = extract<47:40>(v2916)
  t235 = extract<39:32>(v2916)
  t236 = extract<31:24>(v2916)
  t237 = extract<23:16>(v2916)
  t238 = extract<15:8>(v2916)
  t239 = extract<63:56>(v3229)
  t240 = extract<55:48>(v3229)
  t241 = extract<47:40>(v3229)
  t242 = extract<39:32>(v3229)
  t243 = extract<31:24>(v3229)
  t244 = extract<23:16>(v3229)
  t245 = extract<15:8>(v3229)
  t246 = extract<63:56>(v3242)
  t247 = extract<55:48>(v3242)
  t248 = extract<47:40>(v3242)
  t249 = extract<39:32>(v3242)
  t250 = extract<31:24>(v3242)
  t251 = extract<23:16>(v3242)
  t252 = extract<15:8>(v3242)
  t253 = extract<63:56>(v3270)
  t254 = extract<55:48>(v3270)
  t255 = extract<47:40>(v3270)
  t256 = extract<39:32>(v3270)
  t257 = extract<31:24>(v3270)
  t258 = extract<23:16>(v3270)
  t259 = extract<15:8>(v3270)
  t260 = extract<63:56>(v3287)
  t261 = extract<55:48>(v3287)
  t262 = extract<47:40>(v3287)
  t263 = extract<39:32>(v3287)
  t264 = extract<31:24>(v3287)
  t265 = extract<23:16>(v3287)
  t266 = extract<15:8>(v3287)
  t267 = (v4238 - v4245)
  t268 = (extract<31:0>(v4264) & extract<31:0>(v4187))
  t269 = extract<63:56>(v4320)
  t270 = extract<55:48>(v4320)
  t271 = extract<47:40>(v4320)
  t272 = extract<39:32>(v4320)
  t273 = extract<31:24>(v4319)
  t274 = extract<23:16>(v4319)
  t275 = extract<15:8>(v4319)
  t276 = (v5062 - v5069)
  t277 = extract<63:56>(v5163)
  t278 = extract<55:48>(v5163)
  t279 = extract<47:40>(v5163)
  t280 = extract<39:32>(v5163)
  t281 = extract<31:24>(v5163)
  t282 = extract<23:16>(v5163)
  t283 = extract<15:8>(v5163)
  t284 = extract<63:56>(v5699)
  t285 = extract<55:48>(v5699)
  t286 = extract<47:40>(v5699)
  t287 = extract<39:32>(v5699)
  t288 = extract<31:24>(v5699)
  t289 = extract<23:16>(v5699)
  t290 = extract<15:8>(v5699)
  t291 = ((extract<31:0>(v5762) + 0xffffffff) + 0x1)
  t292 = (v5786 - v5734)
  t293 = (v5777 + zext<?>(v5795))
  t294 = extract<63:56>(v5866)
  t295 = extract<55:48>(v5866)
  t296 = extract<47:40>(v5866)
  t297 = extract<39:32>(v5866)
  t298 = extract<31:24>(v5866)
  t299 = extract<23:16>(v5866)
  t300 = extract<15:8>(v5866)
  t301 = extract<63:56>(v5885)
  t302 = extract<55:48>(v5885)
  t303 = extract<47:40>(v5885)
  t304 = extract<39:32>(v5885)
  t305 = extract<31:24>(v5885)
  t306 = extract<23:16>(v5885)
  t307 = extract<15:8>(v5885)
  t308 = extract<63:56>((v2875 + v5858))
  t309 = extract<55:48>((v2875 + v5858))
  t310 = extract<47:40>((v2875 + v5858))
  t311 = extract<39:32>((v2875 + v5858))
  t312 = extract<31:24>((v2875 + v5858))
  t313 = extract<23:16>((v2875 + v5858))
  t314 = extract<15:8>((v2875 + v5858))
  t315 = extract<63:56>(v6010)
  t316 = extract<55:48>(v6010)
  t317 = extract<47:40>(v6010)
  t318 = extract<39:32>(v6010)
  t319 = extract<31:24>(v6010)
  t320 = extract<23:16>(v6010)
  t321 = extract<15:8>(v6010)
  t322 = extract<63:56>(v6264)
  t323 = extract<55:48>(v6264)
  t324 = extract<47:40>(v6264)
  t325 = extract<39:32>(v6264)
  t326 = extract<31:24>(v6264)
  t327 = extract<23:16>(v6264)
  t328 = extract<15:8>(v6264)
  t329 = extract<63:56>(v6254)
  t330 = extract<55:48>(v6254)
  t331 = extract<47:40>(v6254)
  t332 = extract<39:32>(v6254)
  t333 = extract<31:24>(v6254)
  t334 = extract<23:16>(v6254)
  t335 = extract<15:8>(v6254)
  t336 = extract<63:56>(v6324)
  t337 = extract<55:48>(v6324)
  t338 = extract<47:40>(v6324)
  t339 = extract<39:32>(v6324)
  t340 = extract<31:24>(v6324)
  t341 = extract<23:16>(v6324)
  t342 = extract<15:8>(v6324)
  t343 = extract<63:56>(v6357)
  t344 = extract<55:48>(v6357)
  t345 = extract<47:40>(v6357)
  t346 = extract<39:32>(v6357)
  t347 = extract<31:24>(v6357)
  t348 = extract<23:16>(v6357)
  t349 = extract<15:8>(v6357)
  t350 = extract<63:56>(v6418)
  t351 = extract<55:48>(v6418)
  t352 = extract<47:40>(v6418)
  t353 = extract<39:32>(v6418)
  t354 = extract<31:24>(v6418)
  t355 = extract<23:16>(v6418)
  t356 = extract<15:8>(v6418)
  t357 = extract<63:56>(v6513)
  t358 = extract<55:48>(v6513)
  t359 = extract<47:40>(v6513)
  t360 = extract<39:32>(v6513)
  t361 = extract<31:24>(v6513)
  t362 = extract<23:16>(v6513)
  t363 = extract<15:8>(v6513)
  t364 = extract<7:0>(v6886)
  t365 = (0x2 * extract<7:0>(v6886))
  t366 = (0x3 * extract<7:0>(v6886))
  t367 = (0x4 * extract<7:0>(v6886))
  t368 = (0x5 * extract<7:0>(v6886))
  t369 = (0x6 * extract<7:0>(v6886))
  t370 = (0x7 * extract<7:0>(v6886))
  t371 = (0x8 * extract<7:0>(v6886))
  t372 = (0x9 * extract<7:0>(v6886))
  t373 = (0xa * extract<7:0>(v6886))
  t374 = (0xb * extract<7:0>(v6886))
  t375 = (0xc * extract<7:0>(v6886))
  t376 = (0xd * extract<7:0>(v6886))
  t377 = (0xe * extract<7:0>(v6886))
  t378 = (0xf * extract<7:0>(v6886))
  t379 = (0x10 * extract<7:0>(v6886))
  t380 = (0x11 * extract<7:0>(v6886))
  t381 = (0x12 * extract<7:0>(v6886))
  t382 = (0x13 * extract<7:0>(v6886))
  t383 = (0x14 * extract<7:0>(v6886))
  t384 = (0x15 * extract<7:0>(v6886))
  t385 = (0x16 * extract<7:0>(v6886))
  t386 = (0x17 * extract<7:0>(v6886))
  t387 = (0x18 * extract<7:0>(v6886))
  t388 = (0x19 * extract<7:0>(v6886))
  t389 = (0x1a * extract<7:0>(v6886))
  t390 = (0x1b * extract<7:0>(v6886))
  t391 = (0x1c * extract<7:0>(v6886))
  t392 = (0x1d * extract<7:0>(v6886))
  t393 = (0x1e * extract<7:0>(v6886))
  t394 = (0x1f * extract<7:0>(v6886))
  t395 = (0x20 * extract<7:0>(v6886))
  t396 = (0x21 * extract<7:0>(v6886))
  t397 = (0x22 * extract<7:0>(v6886))
  t398 = (0x23 * extract<7:0>(v6886))
  t399 = (0x24 * extract<7:0>(v6886))
  t400 = (0x25 * extract<7:0>(v6886))
  t401 = (0x26 * extract<7:0>(v6886))
  t402 = (0x27 * extract<7:0>(v6886))
  t403 = (0x28 * extract<7:0>(v6886))
  t404 = (0x29 * extract<7:0>(v6886))
  t405 = (0x2a * extract<7:0>(v6886))
  t406 = (0x2b * extract<7:0>(v6886))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142b9aa46: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14266b541: mov rbp, rsp
    rbp = v2770;

    // 0x14266b54b: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x14266b565: mov r10, rcx
    r10 = v2811;

    // 0x14266b568: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x14266b584: mov rcx, rsi
    rcx = v2815;

    // 0x14266b587: mov r9, rsi
    r9 = v2815;

    // 0x14266b591: sub rcx, rdi
    rcx = t1;

    // 0x14266b594: add rcx, rax
    rcx = t2;

    // 0x14266b5a1: add r8, rcx
    r8 = t3;

    // 0x14266b5ca: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14266b5cf: add rax, rcx
    rax = v2914;

    // 0x14266b5f5: mov r11, rcx
    r11 = v2961;

    // 0x14266b60a: mov rbx, rcx
    rbx = v2982;

    // 0x14266b620: mov rcx, rdx
    rcx = v2792;

    // 0x14266b62b: mov rax, rdi
    rax = v2826;

    // 0x14266b62e: sub rax, r9
    rax = t4;

    // 0x14266b631: sub rax, r14
    rax = t5;

    // 0x14266b63e: add rdx, rax
    rdx = t6;

    // 0x14266b641: mov rax, rsi
    rax = v3016;

    // 0x14266b644: or rax, r11
    rax = v3057;

    // 0x14266b64b: imul rdx, rax
    rdx = v3049;

    // 0x14266b65f: sub rax, rdx
    rax = t7;

    // 0x14266b66c: add rsi, rax
    rsi = t8;

    // 0x14266b66f: add r14, r9
    r14 = t9;

    // 0x14266b672: add r14, rdx
    r14 = t10;

    // 0x14266b67d: add r14, rsi
    r14 = v3124;

    // 0x14266b69a: mov r9, rcx
    r9 = v3014;

    // 0x14266b6b8: add rsi, rax
    rsi = v3157;

    // 0x14266b6bb: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14266b6c3: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14266b6cf: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x14266b6d8: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14266b6e0: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x14266b6ec: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x14266b6f8: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x14266b700: mov r15, qword ptr [r12 + 0x158]
    r15 = v2059;

    // 0x14266b708: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x14266b746: sub rdi, r8
    rdi = v3352;

    // 0x14266b759: add rsi, r8
    rsi = v3378;

    // 0x14266b760: add rsi, r9
    rsi = v3386;

    // 0x14266b767: mov rax, rdx
    rax = v3283;

    // 0x14266b797: add rdi, r8
    rdi = v3428;

    // 0x14266b7c9: mov rax, rdi
    rax = v3447;

    // 0x14266b7d0: mov r9, rdi
    r9 = v3447;

    // 0x14266b81b: mov rcx, rdi
    rcx = v3447;

    // 0x14266b8a9: mov r13, qword ptr [rbp - 0x88]
    r13 = v3014;

    // 0x14266b8c7: mov r12, qword ptr [rbp - 0x10]
    r12 = v2982;

    // 0x14266b8cf: mov rdi, r14
    rdi = v3762;

    // 0x14266b8d5: sub rdi, rax
    rdi = v3884;

    // 0x14266b8d8: add rax, rdx
    rax = v3821;

    // 0x14266b8ea: mov r8, r15
    r8 = v3285;

    // 0x14266b8ed: xor r8, rdx
    r8 = t11;

    // 0x14266b8f0: imul r8, rdx
    r8 = t12;

    // 0x14266b8f4: mov rcx, r8
    rcx = v3923;

    // 0x14266b8f7: shr rcx, 0x3c
    rcx = t13;

    // 0x14266b8fb: mov r9, r8
    r9 = v3923;

    // 0x14266b8fe: shr r9, 0x20
    r9 = t14;

    // 0x14266b902: shr r9, cl
    r9 = t15;

    // 0x14266b905: add rdi, rax
    rdi = v3900;

    // 0x14266b908: xor r9, r8
    r9 = t16;

    // 0x14266b90b: imul r9, rdx
    r9 = t17;

    // 0x14266b919: mov rdx, r15
    rdx = v3285;

    // 0x14266b91c: xor rdx, rax
    rdx = t18;

    // 0x14266b91f: imul rdx, rax
    rdx = t19;

    // 0x14266b923: mov rcx, rdx
    rcx = v3982;

    // 0x14266b926: shr rcx, 0x3c
    rcx = t20;

    // 0x14266b92a: mov r10, rdx
    r10 = v3982;

    // 0x14266b92d: shr r10, 0x20
    r10 = t21;

    // 0x14266b931: shr r10, cl
    r10 = t22;

    // 0x14266b934: xor r10, rdx
    r10 = t23;

    // 0x14266b937: imul r10, rax
    r10 = t24;

    // 0x14266b93b: xor r10, r9
    r10 = t25;

    // 0x14266b948: add r8, r10
    r8 = t26;

    // 0x14266b955: mov r10, r15
    r10 = v3285;

    // 0x14266b958: xor r10, rdx
    r10 = t27;

    // 0x14266b95b: imul r10, rdx
    r10 = t28;

    // 0x14266b95f: mov rcx, r10
    rcx = v4050;

    // 0x14266b962: shr rcx, 0x3c
    rcx = t29;

    // 0x14266b966: mov rax, r10
    rax = v4050;

    // 0x14266b969: shr rax, 0x20
    rax = t30;

    // 0x14266b96d: shr rax, cl
    rax = t31;

    // 0x14266b970: xor rax, r10
    rax = t32;

    // 0x14266b973: imul rax, rdx
    rax = t33;

    // 0x14266b977: xor rax, r9
    rax = t34;

    // 0x14266b984: mov r10, r15
    r10 = v3285;

    // 0x14266b987: xor r10, rdx
    r10 = t35;

    // 0x14266b98a: imul r10, rdx
    r10 = t36;

    // 0x14266b98e: mov rcx, r10
    rcx = v4108;

    // 0x14266b991: shr rcx, 0x3c
    rcx = t37;

    // 0x14266b995: mov r11, r10
    r11 = v4108;

    // 0x14266b998: shr r11, 0x20
    r11 = t38;

    // 0x14266b99c: shr r11, cl
    r11 = t39;

    // 0x14266b9a9: xor rcx, rax
    rcx = t40;

    // 0x14266b9ac: xor r11, r10
    r11 = t41;

    // 0x14266b9af: imul r11, rdx
    r11 = t42;

    // 0x14266b9b3: xor r11, r9
    r11 = t43;

    // 0x14266b9c0: xor rax, r11
    rax = t44;

    // 0x14266b9c5: or rax, rcx
    rax = t45;

    // 0x14266b9c8: sete bl
    rbx = t46;

    // 0x14266b9d5: xor r15, rax
    r15 = t47;

    // 0x14266b9d8: imul r15, rax
    r15 = t48;

    // 0x14266b9dc: mov rcx, r15
    rcx = v4198;

    // 0x14266b9df: shr rcx, 0x3c
    rcx = t49;

    // 0x14266b9e3: mov rdx, r15
    rdx = v4198;

    // 0x14266b9e6: shr rdx, 0x20
    rdx = t50;

    // 0x14266b9ea: shr rdx, cl
    rdx = t51;

    // 0x14266b9ed: xor rdx, r15
    rdx = t52;

    // 0x14266b9f0: imul rdx, rax
    rdx = t53;

    // 0x14266b9f4: xor rdx, r9
    rdx = t54;

    // 0x14266ba06: sete cl
    rcx = t55;

    // 0x14266ba09: mov r10, rcx
    r10 = v4262;

    // 0x14266ba16: mov r9, r14
    r9 = v3762;

    // 0x14266ba19: xor r9, rax
    r9 = v4266;

    // 0x14266ba20: mov rcx, r9
    rcx = v4277;

    // 0x14266ba27: mov rdx, r9
    rdx = v4277;

    // 0x14266ba3f: and r10d, ebx
    r10 = t56;

    // 0x14266ba57: mov rdi, r14
    rdi = v3762;

    // 0x14266ba5a: xor rdi, rsi
    rdi = v4349;

    // 0x14266ba61: mov rcx, rdi
    rcx = v4360;

    // 0x14266ba68: mov rax, rdi
    rax = v4360;

    // 0x14266ba86: mov rdi, r14
    rdi = v3762;

    // 0x14266ba89: xor rdi, rsi
    rdi = v4407;

    // 0x14266ba90: mov rcx, rdi
    rcx = v4418;

    // 0x14266ba97: mov r9, rdi
    r9 = v4418;

    // 0x14266bac5: imul r8, r10
    r8 = t57;

    // 0x14266bacc: mov r11, r12
    r11 = v3876;

    // 0x14266bae0: sub rdx, r8
    rdx = t58;

    // 0x14266bae3: add rdx, 0x29848
    rdx = t59;

    // 0x14266bafe: mov rdi, r14
    rdi = v3762;

    // 0x14266bb08: xor rdi, rsi
    rdi = v4540;

    // 0x14266bb0f: mov rcx, rdi
    rcx = v4562;

    // 0x14266bb16: mov r9, rdi
    r9 = v4562;

    // 0x14266bb2a: mov rbx, r11
    rbx = v4602;

    // 0x14266bb43: mov r11, rsi
    r11 = v4635;

    // 0x14266bb50: mov rdi, r14
    rdi = v3762;

    // 0x14266bb53: xor rdi, rsi
    rdi = v4639;

    // 0x14266bb5a: mov rcx, rdi
    rcx = v4650;

    // 0x14266bb61: mov r9, rdi
    r9 = v4650;

    // 0x14266bb89: add rdx, r8
    rdx = v4483;

    // 0x14266bb8c: mov rax, r9
    rax = v4710;

    // 0x14266bb8f: sub rax, rdx
    rax = t60;

    // 0x14266bb9c: add rdi, rax
    rdi = t61;

    // 0x14266bba3: add rdi, rdx
    rdi = v4728;

    // 0x14266bbb0: mov r11, qword ptr [rbp - 0x20]
    r11 = v3270;

    // 0x14266bbb4: mov r8, r11
    r8 = v4770;

    // 0x14266bbb7: xor r8, rsi
    r8 = t62;

    // 0x14266bbba: imul r8, rsi
    r8 = t63;

    // 0x14266bbbe: mov rcx, r8
    rcx = v4781;

    // 0x14266bbc1: shr rcx, 0x3c
    rcx = t64;

    // 0x14266bbc5: mov rax, r8
    rax = v4781;

    // 0x14266bbc8: shr rax, 0x20
    rax = t65;

    // 0x14266bbcc: shr rax, cl
    rax = t66;

    // 0x14266bbd9: mov rbx, r11
    rbx = v4770;

    // 0x14266bbdc: xor rbx, r9
    rbx = t67;

    // 0x14266bbdf: imul rbx, r9
    rbx = t68;

    // 0x14266bbe3: mov rcx, rbx
    rcx = v4821;

    // 0x14266bbe6: shr rcx, 0x3c
    rcx = t69;

    // 0x14266bbea: mov rdx, rbx
    rdx = v4821;

    // 0x14266bbed: shr rdx, 0x20
    rdx = t70;

    // 0x14266bbf1: shr rdx, cl
    rdx = t71;

    // 0x14266bbf4: xor rax, r8
    rax = t72;

    // 0x14266bbf7: imul rax, rsi
    rax = t73;

    // 0x14266bbfb: xor rdx, rbx
    rdx = t74;

    // 0x14266bbfe: imul rdx, r9
    rdx = t75;

    // 0x14266bc02: xor rax, rdx
    rax = t76;

    // 0x14266bc0f: xor rsi, rax
    rsi = t77;

    // 0x14266bc1c: mov r8, r11
    r8 = v4770;

    // 0x14266bc1f: xor r8, rax
    r8 = t78;

    // 0x14266bc22: imul r8, rax
    r8 = t79;

    // 0x14266bc26: mov rcx, r8
    rcx = v4899;

    // 0x14266bc29: shr rcx, 0x3c
    rcx = t80;

    // 0x14266bc2d: mov r9, r8
    r9 = v4899;

    // 0x14266bc30: shr r9, 0x20
    r9 = t81;

    // 0x14266bc34: shr r9, cl
    r9 = t82;

    // 0x14266bc37: xor r9, r8
    r9 = t83;

    // 0x14266bc3a: imul r9, rax
    r9 = t84;

    // 0x14266bc3e: xor r9, rdx
    r9 = t85;

    // 0x14266bc4b: xor rax, r9
    rax = t86;

    // 0x14266bc51: mov r12, r13
    r12 = v3841;

    // 0x14266bc54: mov r10, qword ptr [rbp - 0x18]
    r10 = v2963;

    // 0x14266bc65: sub r9, rdi
    r9 = t87;

    // 0x14266bc73: or rax, rsi
    rax = t88;

    // 0x14266bc76: sete sil
    rsi = t89;

    // 0x14266bc84: mov r8, r11
    r8 = v4770;

    // 0x14266bc87: xor r8, rax
    r8 = t90;

    // 0x14266bc8a: imul r8, rax
    r8 = t91;

    // 0x14266bc8e: mov rcx, r8
    rcx = v5015;

    // 0x14266bc91: shr rcx, 0x3c
    rcx = t92;

    // 0x14266bc95: mov rbx, r8
    rbx = v5015;

    // 0x14266bc98: shr rbx, 0x20
    rbx = t93;

    // 0x14266bc9c: shr rbx, cl
    rbx = t94;

    // 0x14266bc9f: and sil, r10b
    rsi = t95;

    // 0x14266bca2: xor rbx, r8
    rbx = t96;

    // 0x14266bca5: imul rbx, rax
    rbx = t97;

    // 0x14266bca9: xor rbx, rdx
    rbx = t98;

    // 0x14266bcbb: sete cl
    rcx = t99;

    // 0x14266bcbe: mov r10, rcx
    r10 = v5086;

    // 0x14266bccb: mov r8, r11
    r8 = v4770;

    // 0x14266bcce: xor r8, rax
    r8 = t100;

    // 0x14266bcd1: imul r8, rax
    r8 = t101;

    // 0x14266bcd5: mov rcx, r8
    rcx = v5101;

    // 0x14266bcd8: shr rcx, 0x3c
    rcx = t102;

    // 0x14266bcdc: mov r11, r8
    r11 = v5101;

    // 0x14266bcdf: shr r11, 0x20
    r11 = t103;

    // 0x14266bce3: shr r11, cl
    r11 = t104;

    // 0x14266bced: mov r15, r10
    r15 = v5132;

    // 0x14266bcf4: xor r11, r8
    r11 = t105;

    // 0x14266bcf7: imul r11, rax
    r11 = t106;

    // 0x14266bcfb: xor r11, rdx
    r11 = t107;

    // 0x14266bd02: mov rax, r11
    rax = v5163;

    // 0x14266bd05: sub rax, rdi
    rax = t108;

    // 0x14266bd08: sub rax, r9
    rax = v5183;

    // 0x14266bd15: mov r10, qword ptr [rbp - 0x58]
    r10 = v3300;

    // 0x14266bd19: mov rbx, r10
    rbx = v5201;

    // 0x14266bd1c: xor rbx, rsi
    rbx = v5199;

    // 0x14266bd23: mov rcx, rbx
    rcx = v5212;

    // 0x14266bd2a: mov r8, rbx
    r8 = v5212;

    // 0x14266bd3e: add rdx, rax
    rdx = t109;

    // 0x14266bd52: mov rbx, r10
    rbx = v5201;

    // 0x14266bd55: xor rbx, rax
    rbx = v5262;

    // 0x14266bd5c: mov rcx, rbx
    rcx = v5273;

    // 0x14266bd63: mov rsi, rbx
    rsi = v5273;

    // 0x14266bd6a: shr rsi, cl
    rsi = v5288;

    // 0x14266bd8e: mov rbx, r10
    rbx = v5201;

    // 0x14266bd91: mov r11, r10
    r11 = v5201;

    // 0x14266bd94: xor rbx, r8
    rbx = v5329;

    // 0x14266bd9b: mov rcx, rbx
    rcx = v5342;

    // 0x14266bda2: mov r14, rbx
    r14 = v5342;

    // 0x14266bdc7: mov r10, qword ptr [rbp - 8]
    r10 = v2813;

    // 0x14266bdd5: add r13, rdi
    r13 = v4760;

    // 0x14266bde2: sub r14, r13
    r14 = t110;

    // 0x14266be04: mov rbx, r11
    rbx = v5333;

    // 0x14266be07: xor rbx, r8
    rbx = v5459;

    // 0x14266be0e: mov rcx, rbx
    rcx = v5470;

    // 0x14266be15: mov r15, rbx
    r15 = v5470;

    // 0x14266be40: mov r10, r8
    r10 = v5541;

    // 0x14266be4d: mov r8, r11
    r8 = v5333;

    // 0x14266be50: xor r8, r15
    r8 = v5545;

    // 0x14266be57: mov rcx, r8
    rcx = v5556;

    // 0x14266be5e: mov r11, r8
    r11 = v5556;

    // 0x14266be7f: mov rax, r11
    rax = v5605;

    // 0x14266be82: sub rax, rdi
    rax = t111;

    // 0x14266be85: sub rax, r9
    rax = v5625;

    // 0x14266be88: sub rax, rdx
    rax = v5633;

    // 0x14266be8b: sub rax, r14
    rax = v5641;

    // 0x14266be98: add rcx, rax
    rcx = t112;

    // 0x14266be9b: add r13, qword ptr [rbp - 0x70]
    r13 = t113;

    // 0x14266be9f: add r13, r14
    r13 = v5667;

    // 0x14266beac: add rax, r13
    rax = t114;

    // 0x14266beb3: mov r9, r10
    r9 = v5587;

    // 0x14266beb6: add rax, rcx
    rax = v5685;

    // 0x14266bebd: mov r13, qword ptr [rbp - 0x38]
    r13 = v4320;

    // 0x14266bec1: mov rax, r13
    rax = v5718;

    // 0x14266bec4: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2916;

    // 0x14266bec8: imul rax, rdi
    rax = t115;

    // 0x14266bed6: mov rbx, qword ptr [rbp - 0x68]
    rbx = v3242;

    // 0x14266beda: mov rdx, rbx
    rdx = v5730;

    // 0x14266bedd: and rdx, rcx
    rdx = t116;

    // 0x14266bee0: mov r14, qword ptr [rbp - 0x40]
    r14 = v3283;

    // 0x14266bee4: mov rsi, r14
    rsi = v5741;

    // 0x14266beeb: mov r8, rbx
    r8 = v5730;

    // 0x14266beee: sub r8, rsi
    r8 = v5752;

    // 0x14266bef1: shr rbx, 0x24
    rbx = t117;

    // 0x14266bef9: adc ebx, -1
    rbx = t118;

    // 0x14266befc: and r8, rcx
    r8 = t119;

    // 0x14266bf02: adc ebx, 0
    rbx = t120;

    // 0x14266bf05: shl rbx, 0x24
    rbx = t121;

    // 0x14266bf09: or rbx, r8
    rbx = t122;

    // 0x14266bf0c: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2895;

    // 0x14266bf10: lea rcx, [rdx + rbx]
    rcx = v5817;

    // 0x14266bf14: add rdx, qword ptr [rbp - 0xb8]
    rdx = v2815;

    // 0x14266bf1b: sub rcx, rax
    rcx = t123;

    // 0x14266bf1e: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4491;

    // 0x14266bf26: sub rdx, rax
    rdx = t124;

    // 0x14266bf29: add rax, rcx
    rax = v5724;

    // 0x14266bf2c: sub rdx, rcx
    rdx = v5850;

    // 0x14266bf33: sub rdi, rax
    rdi = t125;

    // 0x14266bf49: or rdi, qword ptr [rbp - 0x28]
    rdi = v3016;

    // 0x14266bf74: mov rax, r14
    rax = v5741;

    // 0x14266bf77: mov r15, r14
    r15 = v5741;

    // 0x14266bf7d: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3821;

    // 0x14266bf84: mov rdx, r13
    rdx = v5718;

    // 0x14266bf87: imul rdx, r15
    rdx = t126;

    // 0x14266bf92: sub rax, rdx
    rax = t127;

    // 0x14266bf95: mov r12, rsi
    r12 = v5844;

    // 0x14266bfbc: mov rcx, r12
    rcx = v6066;

    // 0x14266bfc3: mov rax, qword ptr [rbp - 0x10]
    rax = v4978;

    // 0x14266bfc7: or rax, qword ptr [rbp - 0x18]
    rax = v5132;

    // 0x14266bfcb: or rdi, rax
    rdi = v5934;

    // 0x14266bfce: mov rdx, rdi
    rdx = v6092;

    // 0x14266bfd1: mov r12, qword ptr [rbp - 0x98]
    r12 = v5433;

    // 0x14266bfd8: or rdx, r12
    rdx = v6099;

    // 0x14266bfdb: mov r14, r9
    r14 = v5697;

    // 0x14266bfde: or rdx, r9
    rdx = v6103;

    // 0x14266bfe1: mov r8, qword ptr [rbp - 0xa0]
    r8 = v4681;

    // 0x14266bfe8: or rdx, r8
    rdx = v6112;

    // 0x14266bfeb: mov r9, rax
    r9 = v6085;

    // 0x14266bfee: mov rsi, rax
    rsi = v6085;

    // 0x14266bff5: or r9, r12
    r9 = v6101;

    // 0x14266bff8: or r9, r14
    r9 = v6110;

    // 0x14266bffb: or r9, r8
    r9 = v6119;

    // 0x14266bffe: or rdi, r8
    rdi = v6092;

    // 0x14266c00b: lea r13, [rcx + rax]
    r13 = v6171;

    // 0x14266c013: or r8, rsi
    r8 = v6130;

    // 0x14266c016: mov rax, qword ptr [rbp - 0x48]
    rax = v5885;

    // 0x14266c01e: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5866;

    // 0x14266c022: sub rsi, r8
    rsi = v6192;

    // 0x14266c025: sub rax, r8
    rax = v6186;

    // 0x14266c028: mov rcx, qword ptr [rbp - 0x80]
    rcx = t128;

    // 0x14266c02c: add rcx, r8
    rcx = v6210;

    // 0x14266c033: sub rax, rsi
    rax = v6202;

    // 0x14266c036: add rcx, rsi
    rcx = v6212;

    // 0x14266c043: add r8, rcx
    r8 = t129;

    // 0x14266c04a: add r8, rax
    r8 = v6242;

    // 0x14266c04d: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2673;

    // 0x14266c054: mov rax, qword ptr [rbp - 8]
    rax = v5699;

    // 0x14266c05f: mov rax, qword ptr [rbp - 0xc8]
    rax = v3229;

    // 0x14266c066: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5943;

    // 0x14266c06a: sub rax, rsi
    rax = t130;

    // 0x14266c077: add r8, rax
    r8 = t131;

    // 0x14266c087: imul r8, rdx
    r8 = v6302;

    // 0x14266c08b: add rax, r8
    rax = t132;

    // 0x14266c092: mov rax, qword ptr [rbp - 0x68]
    rax = v3242;

    // 0x14266c096: sub rax, rbx
    rax = t133;

    // 0x14266c099: imul rax, rdx
    rax = v6345;

    // 0x14266c09d: add rax, rbx
    rax = t134;

    // 0x14266c0a4: mov rax, qword ptr [rbp - 0x60]
    rax = v3821;

    // 0x14266c0a8: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6010;

    // 0x14266c0ac: add rax, rdx
    rax = t135;

    // 0x14266c0af: sub r15, rdx
    r15 = t136;

    // 0x14266c0b2: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6043;

    // 0x14266c0b6: add rax, rdx
    rax = v6380;

    // 0x14266c0b9: sub r15, rdx
    r15 = v6388;

    // 0x14266c0c0: add r15, rax
    r15 = v6398;

    // 0x14266c0ca: mov r8, rcx
    r8 = v6262;

    // 0x14266c0cd: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3287;

    // 0x14266c0d4: mov rax, qword ptr [rbp - 0xb0]
    rax = v3762;

    // 0x14266c0db: sub rcx, rax
    rcx = v6439;

    // 0x14266c0de: imul rdi, rcx
    rdi = v6443;

    // 0x14266c0e2: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3300;

    // 0x14266c0e6: sub rdx, rax
    rdx = v6455;

    // 0x14266c0e9: add rax, rdi
    rax = v6451;

    // 0x14266c0ec: sub rdx, rdi
    rdx = t137;

    // 0x14266c0ef: sub rcx, rdi
    rcx = t138;

    // 0x14266c0f6: add rax, rdx
    rax = v6465;

    // 0x14266c0f9: sub rcx, rdx
    rcx = v6481;

    // 0x14266c100: add rcx, rax
    rcx = v6493;

    // 0x14266c10a: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3216;

    // 0x14266c111: mov r9, qword ptr [rbp - 0xa8]
    r9 = v4710;

    // 0x14266c128: mov r11, qword ptr [rbp - 0x10]
    r11 = v6085;

    // 0x14266c130: mov rdx, qword ptr [rbp - 0x90]
    rdx = v5605;

    // 0x14266c13a: sub rdx, rax
    rdx = v6570;

    // 0x14266c13d: mov rsi, rdx
    rsi = v6578;

    // 0x14266c150: add r9, rax
    r9 = v6598;

    // 0x14266c164: add rax, rdx
    rax = v6616;

    // 0x14266c178: add rax, qword ptr [rbp - 0x20]
    rax = t139;

    // 0x14266c181: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3257;

    // 0x14266c195: add rdx, rax
    rdx = v6673;

    // 0x14266c19f: mov rdi, qword ptr [rbp - 0x30]
    rdi = v6066;

    // 0x14266c1a3: sub rdi, r13
    rdi = v6700;

    // 0x14266c1b0: add rax, rdi
    rax = v6710;

    // 0x14266c1b7: sub rdi, rax
    rdi = v6702;

    // 0x14266c1c4: add rdx, rdi
    rdx = v6732;

    // 0x14266c1cb: sub rdi, rdx
    rdi = v6724;

    // 0x14266c1d8: add rdi, rsi
    rdi = v6754;

    // 0x14266c1df: add r10, rcx
    r10 = v6661;

    // 0x14266c1e2: add r10, r13
    r10 = v6768;

    // 0x14266c1e5: add r10, rax
    r10 = v6776;

    // 0x14266c1e8: add r10, rdx
    r10 = v6784;

    // 0x14266c1eb: add r10, rdi
    r10 = v6792;

    // 0x14266c1fb: add rax, qword ptr [rbp - 8]
    rax = t140;

    // 0x14266c1ff: mov r12, r8
    r12 = v6437;

    // 0x14266c209: pop rbp
    rbp = v2057;

    // 0x1403edcb7: mov rsp, r12
    rsp = v6826;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6254;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6324;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6357;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6418;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6513;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403edcc7: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t141;
    *(uint8_t*)0x7fff001fee4e = t142;
    *(uint8_t*)0x7fff001fee4d = t143;
    *(uint8_t*)0x7fff001fee4c = t144;
    *(uint8_t*)0x7fff001fee4b = t145;
    *(uint8_t*)0x7fff001fee4a = t146;
    *(uint8_t*)0x7fff001fee49 = t147;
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
    *(uint8_t*)0x7fff001fee77 = t148;
    *(uint8_t*)0x7fff001fee76 = t149;
    *(uint8_t*)0x7fff001fee75 = t150;
    *(uint8_t*)0x7fff001fee74 = t151;
    *(uint8_t*)0x7fff001fee73 = t152;
    *(uint8_t*)0x7fff001fee72 = t153;
    *(uint8_t*)0x7fff001fee71 = t154;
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
    *(uint8_t*)0x7fff001fee97 = t155;
    *(uint8_t*)0x7fff001fee96 = t156;
    *(uint8_t*)0x7fff001fee95 = t157;
    *(uint8_t*)0x7fff001fee94 = t158;
    *(uint8_t*)0x7fff001fee93 = t159;
    *(uint8_t*)0x7fff001fee92 = t160;
    *(uint8_t*)0x7fff001fee91 = t161;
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
    *(uint8_t*)0x7fff001feecf = t162;
    *(uint8_t*)0x7fff001feece = t163;
    *(uint8_t*)0x7fff001feecd = t164;
    *(uint8_t*)0x7fff001feecc = t165;
    *(uint8_t*)0x7fff001feecb = t166;
    *(uint8_t*)0x7fff001feeca = t167;
    *(uint8_t*)0x7fff001feec9 = t168;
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
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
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
    *(uint8_t*)0x7fff001fee27 = t169;
    *(uint8_t*)0x7fff001fee26 = t170;
    *(uint8_t*)0x7fff001fee25 = t171;
    *(uint8_t*)0x7fff001fee24 = t172;
    *(uint8_t*)0x7fff001fee23 = t173;
    *(uint8_t*)0x7fff001fee22 = t174;
    *(uint8_t*)0x7fff001fee21 = t175;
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
    *(uint8_t*)0x7fff001fef2f = t176;
    *(uint8_t*)0x7fff001fef2e = t177;
    *(uint8_t*)0x7fff001fef2d = t178;
    *(uint8_t*)0x7fff001fef2c = t179;
    *(uint8_t*)0x7fff001fef2b = t180;
    *(uint8_t*)0x7fff001fef2a = t181;
    *(uint8_t*)0x7fff001fef29 = t182;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t183;
    *(uint8_t*)0x7fff001fef3e = t184;
    *(uint8_t*)0x7fff001fef3d = t185;
    *(uint8_t*)0x7fff001fef3c = t186;
    *(uint8_t*)0x7fff001fef3b = t187;
    *(uint8_t*)0x7fff001fef3a = t188;
    *(uint8_t*)0x7fff001fef39 = t189;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t190;
    *(uint8_t*)0x7fff001fef46 = t191;
    *(uint8_t*)0x7fff001fef45 = t192;
    *(uint8_t*)0x7fff001fef44 = t193;
    *(uint8_t*)0x7fff001fef43 = t194;
    *(uint8_t*)0x7fff001fef42 = t195;
    *(uint8_t*)0x7fff001fef41 = t196;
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
    *(uint8_t*)0x7fff001fef67 = t197;
    *(uint8_t*)0x7fff001fef66 = t198;
    *(uint8_t*)0x7fff001fef65 = t199;
    *(uint8_t*)0x7fff001fef64 = t200;
    *(uint8_t*)0x7fff001fef63 = t201;
    *(uint8_t*)0x7fff001fef62 = t202;
    *(uint8_t*)0x7fff001fef61 = t203;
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
    *(uint8_t*)0x7fff001fef97 = t204;
    *(uint8_t*)0x7fff001fef96 = t205;
    *(uint8_t*)0x7fff001fef95 = t206;
    *(uint8_t*)0x7fff001fef94 = t207;
    *(uint8_t*)0x7fff001fef93 = t208;
    *(uint8_t*)0x7fff001fef92 = t209;
    *(uint8_t*)0x7fff001fef91 = t210;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t211;
    *(uint8_t*)0x7fff001fef9e = t212;
    *(uint8_t*)0x7fff001fef9d = t213;
    *(uint8_t*)0x7fff001fef9c = t214;
    *(uint8_t*)0x7fff001fef9b = t215;
    *(uint8_t*)0x7fff001fef9a = t216;
    *(uint8_t*)0x7fff001fef99 = t217;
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
    *(uint8_t*)0x7fff001fefb7 = t218;
    *(uint8_t*)0x7fff001fefb6 = t219;
    *(uint8_t*)0x7fff001fefb5 = t220;
    *(uint8_t*)0x7fff001fefb4 = t221;
    *(uint8_t*)0x7fff001fefb3 = t222;
    *(uint8_t*)0x7fff001fefb2 = t223;
    *(uint8_t*)0x7fff001fefb1 = t224;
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
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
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

    // 0x140484e3d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142b9aa57: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142b9aa68: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14266b540: push rbp
    *(uint8_t*)0x7fff001fee37 = t197;
    *(uint8_t*)0x7fff001fee36 = t198;
    *(uint8_t*)0x7fff001fee35 = t199;
    *(uint8_t*)0x7fff001fee34 = t200;
    *(uint8_t*)0x7fff001fee33 = t201;
    *(uint8_t*)0x7fff001fee32 = t202;
    *(uint8_t*)0x7fff001fee31 = t203;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14266b55f: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x49de5a8a68a91d8c;

    // 0x14266b58a: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t225;
    *(uint8_t*)0x7fff001fed7e = t226;
    *(uint8_t*)0x7fff001fed7d = t227;
    *(uint8_t*)0x7fff001fed7c = t228;
    *(uint8_t*)0x7fff001fed7b = t229;
    *(uint8_t*)0x7fff001fed7a = t230;
    *(uint8_t*)0x7fff001fed79 = t231;
    *(uint64_t*)0x7fff001fed78 = v2815;

    // 0x14266b5b5: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v2875;

    // 0x14266b5c6: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v2895;

    // 0x14266b5d2: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t232;
    *(uint8_t*)0x7fff001fedee = t233;
    *(uint8_t*)0x7fff001feded = t234;
    *(uint8_t*)0x7fff001fedec = t235;
    *(uint8_t*)0x7fff001fedeb = t236;
    *(uint8_t*)0x7fff001fedea = t237;
    *(uint8_t*)0x7fff001fede9 = t238;
    *(uint64_t*)0x7fff001fede8 = v2916;

    // 0x14266b5ef: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x933fbc2659e465ca;

    // 0x14266b604: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xc18eae49810ae0d6;

    // 0x14266b60d: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2982;

    // 0x14266b61d: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xc18eae49810ae0d5;

    // 0x14266b627: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3016;

    // 0x14266b647: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v2963;

    // 0x14266b679: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v2813;

    // 0x14266b69d: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x8;
    *(uint8_t*)0x7fff001fedae = 0xce;
    *(uint8_t*)0x7fff001fedad = 0xf5;
    *(uint8_t*)0x7fff001fedac = 0xd8;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x26;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3014;

    // 0x14266b6bf: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x86;
    *(uint8_t*)0x7fff001fedc6 = 0x15;
    *(uint8_t*)0x7fff001fedc5 = 0x5b;
    *(uint8_t*)0x7fff001fedc4 = 0xe5;
    *(uint8_t*)0x7fff001fedc3 = 0x1c;
    *(uint8_t*)0x7fff001fedc2 = 0xca;
    *(uint8_t*)0x7fff001fedc1 = 0x6a;
    *(uint64_t*)0x7fff001fedc0 = v3216;

    // 0x14266b6c8: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t239;
    *(uint8_t*)0x7fff001fed6e = t240;
    *(uint8_t*)0x7fff001fed6d = t241;
    *(uint8_t*)0x7fff001fed6c = t242;
    *(uint8_t*)0x7fff001fed6b = t243;
    *(uint8_t*)0x7fff001fed6a = t244;
    *(uint8_t*)0x7fff001fed69 = t245;
    *(uint64_t*)0x7fff001fed68 = v3229;

    // 0x14266b6d4: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t246;
    *(uint8_t*)0x7fff001fedce = t247;
    *(uint8_t*)0x7fff001fedcd = t248;
    *(uint8_t*)0x7fff001fedcc = t249;
    *(uint8_t*)0x7fff001fedcb = t250;
    *(uint8_t*)0x7fff001fedca = t251;
    *(uint8_t*)0x7fff001fedc9 = t252;
    *(uint64_t*)0x7fff001fedc8 = v3242;

    // 0x14266b6e8: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x3d;
    *(uint64_t*)0x7fff001fedb8 = v3257;

    // 0x14266b6f4: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t253;
    *(uint8_t*)0x7fff001fee16 = t254;
    *(uint8_t*)0x7fff001fee15 = t255;
    *(uint8_t*)0x7fff001fee14 = t256;
    *(uint8_t*)0x7fff001fee13 = t257;
    *(uint8_t*)0x7fff001fee12 = t258;
    *(uint8_t*)0x7fff001fee11 = t259;
    *(uint64_t*)0x7fff001fee10 = v3270;

    // 0x14266b710: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t260;
    *(uint8_t*)0x7fff001fed66 = t261;
    *(uint8_t*)0x7fff001fed65 = t262;
    *(uint8_t*)0x7fff001fed64 = t263;
    *(uint8_t*)0x7fff001fed63 = t264;
    *(uint8_t*)0x7fff001fed62 = t265;
    *(uint8_t*)0x7fff001fed61 = t266;
    *(uint64_t*)0x7fff001fed60 = v3287;

    // 0x14266b71b: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3300;

    // 0x14266b763: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3283;

    // 0x14266b7a3: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x14266b7e1: cmp r12d, 0xd23bf0
    *(bytes<0>*)<sym> = 0x0;

    // 0x14266b7ef: cmp r8d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14266b82e: cmp r12d, 0xa03001
    *(bytes<0>*)<sym> = 0x0;

    // 0x14266b83b: test edx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14266b853: test r9d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14266b862: cmp ebx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14266b89b: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x53;
    *(uint8_t*)0x7fff001fedd6 = 0xa6;
    *(uint8_t*)0x7fff001fedd5 = 0xa0;
    *(uint8_t*)0x7fff001fedd4 = 0x30;
    *(uint8_t*)0x7fff001fedd3 = 0x1;
    *(uint8_t*)0x7fff001fedd2 = 0xd2;
    *(uint8_t*)0x7fff001fedd1 = 0x3b;
    *(uint64_t*)0x7fff001fedd0 = v3821;

    // 0x14266ba03: cmp rdx, rax
    *(bytes<0>*)<sym> = t267;

    // 0x14266ba3b: mov qword ptr [rcx + rsi], rdi
    *(uint8_t*)0x7fff001ff00f = 0x53;
    *(uint8_t*)0x7fff001ff00e = 0xa6;
    *(uint8_t*)0x7fff001ff00d = 0xa0;
    *(uint8_t*)0x7fff001ff00c = 0x30;
    *(uint8_t*)0x7fff001ff00b = 0x1;
    *(uint8_t*)0x7fff001ff00a = 0xd2;
    *(uint8_t*)0x7fff001ff009 = 0x3b;
    *(uint64_t*)0x7fff001ff008 = v3952;

    // 0x14266ba3f: and r10d, ebx
    *(bytes<0>*)<sym> = t268;

    // 0x14266ba42: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t269;
    *(uint8_t*)0x7fff001fedfe = t270;
    *(uint8_t*)0x7fff001fedfd = t271;
    *(uint8_t*)0x7fff001fedfc = t272;
    *(uint8_t*)0x7fff001fedfb = t273;
    *(uint8_t*)0x7fff001fedfa = t274;
    *(uint8_t*)0x7fff001fedf9 = t275;
    *(uint64_t*)0x7fff001fedf8 = v4320;

    // 0x14266bad2: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v4491;

    // 0x14266bb01: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3762;

    // 0x14266bb3c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x75a1840d288890a3;

    // 0x14266bb71: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4681;

    // 0x14266bb82: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x7;
    *(uint8_t*)0x7fff001fed8e = 0x16;
    *(uint8_t*)0x7fff001fed8d = 0x8d;
    *(uint8_t*)0x7fff001fed8c = 0x9;
    *(uint8_t*)0x7fff001fed8b = 0x93;
    *(uint8_t*)0x7fff001fed8a = 0xfc;
    *(uint8_t*)0x7fff001fed89 = 0xd3;
    *(uint64_t*)0x7fff001fed88 = v4710;

    // 0x14266bc6b: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4978;

    // 0x14266bcb8: cmp rbx, rax
    *(bytes<0>*)<sym> = t276;

    // 0x14266bcf0: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5132;

    // 0x14266bcfe: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = t277;
    *(uint8_t*)0x7fff001fee16 = t278;
    *(uint8_t*)0x7fff001fee15 = t279;
    *(uint8_t*)0x7fff001fee14 = t280;
    *(uint8_t*)0x7fff001fee13 = t281;
    *(uint8_t*)0x7fff001fee12 = t282;
    *(uint8_t*)0x7fff001fee11 = t283;
    *(uint64_t*)0x7fff001fee10 = v5163;

    // 0x14266bde9: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5433;

    // 0x14266be39: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x4d184179b3a3bfe1;

    // 0x14266be78: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0xc8;
    *(uint8_t*)0x7fff001feda6 = 0xd6;
    *(uint8_t*)0x7fff001feda5 = 0xb2;
    *(uint8_t*)0x7fff001feda4 = 0x68;
    *(uint8_t*)0x7fff001feda3 = 0x88;
    *(uint8_t*)0x7fff001feda2 = 0xeb;
    *(uint8_t*)0x7fff001feda1 = 0xdb;
    *(uint64_t*)0x7fff001feda0 = v5605;

    // 0x14266beb9: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t284;
    *(uint8_t*)0x7fff001fee2e = t285;
    *(uint8_t*)0x7fff001fee2d = t286;
    *(uint8_t*)0x7fff001fee2c = t287;
    *(uint8_t*)0x7fff001fee2b = t288;
    *(uint8_t*)0x7fff001fee2a = t289;
    *(uint8_t*)0x7fff001fee29 = t290;
    *(uint64_t*)0x7fff001fee28 = v5699;

    // 0x14266bef5: cmp rsi, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x14266bef9: adc ebx, -1
    *(bytes<0>*)<sym> = t291;

    // 0x14266beff: cmp r8, rdx
    *(bytes<0>*)<sym> = t292;

    // 0x14266bf02: adc ebx, 0
    *(bytes<0>*)<sym> = t293;

    // 0x14266bf2f: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t294;
    *(uint8_t*)0x7fff001fede6 = t295;
    *(uint8_t*)0x7fff001fede5 = t296;
    *(uint8_t*)0x7fff001fede4 = t297;
    *(uint8_t*)0x7fff001fede3 = t298;
    *(uint8_t*)0x7fff001fede2 = t299;
    *(uint8_t*)0x7fff001fede1 = t300;
    *(uint64_t*)0x7fff001fede0 = v5866;

    // 0x14266bf36: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t301;
    *(uint8_t*)0x7fff001fedee = t302;
    *(uint8_t*)0x7fff001feded = t303;
    *(uint8_t*)0x7fff001fedec = t304;
    *(uint8_t*)0x7fff001fedeb = t305;
    *(uint8_t*)0x7fff001fedea = t306;
    *(uint8_t*)0x7fff001fede9 = t307;
    *(uint64_t*)0x7fff001fede8 = v5885;

    // 0x14266bf3a: add qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t308;
    *(uint8_t*)0x7fff001fedb6 = t309;
    *(uint8_t*)0x7fff001fedb5 = t310;
    *(uint8_t*)0x7fff001fedb4 = t311;
    *(uint8_t*)0x7fff001fedb3 = t312;
    *(uint8_t*)0x7fff001fedb2 = t313;
    *(uint8_t*)0x7fff001fedb1 = t314;
    *(uint64_t*)0x7fff001fedb0 = t128;

    // 0x14266bf5a: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0xf6;
    *(uint8_t*)0x7fff001fee0e = 0x1f;
    *(uint8_t*)0x7fff001fee0d = 0x6;
    *(uint8_t*)0x7fff001fee0c = 0x38;
    *(uint8_t*)0x7fff001fee0b = 0x12;
    *(uint8_t*)0x7fff001fee0a = 0xb9;
    *(uint8_t*)0x7fff001fee09 = 0xcd;
    *(uint64_t*)0x7fff001fee08 = v5943;

    // 0x14266bf8b: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t315;
    *(uint8_t*)0x7fff001fedfe = t316;
    *(uint8_t*)0x7fff001fedfd = t317;
    *(uint8_t*)0x7fff001fedfc = t318;
    *(uint8_t*)0x7fff001fedfb = t319;
    *(uint8_t*)0x7fff001fedfa = t320;
    *(uint8_t*)0x7fff001fedf9 = t321;
    *(uint64_t*)0x7fff001fedf8 = v6010;

    // 0x14266bf9c: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6043;

    // 0x14266bfbf: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6066;

    // 0x14266bff1: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6085;

    // 0x14266c058: mov qword ptr [rcx], rax
    *(uint8_t*)0x7fff001fee47 = t322;
    *(uint8_t*)0x7fff001fee46 = t323;
    *(uint8_t*)0x7fff001fee45 = t324;
    *(uint8_t*)0x7fff001fee44 = t325;
    *(uint8_t*)0x7fff001fee43 = t326;
    *(uint8_t*)0x7fff001fee42 = t327;
    *(uint8_t*)0x7fff001fee41 = t328;
    *(uint64_t*)0x7fff001fee40 = v6264;

    // 0x14266c05b: mov qword ptr [rcx + 8], r8
    *(uint8_t*)0x7fff001fee4f = t329;
    *(uint8_t*)0x7fff001fee4e = t330;
    *(uint8_t*)0x7fff001fee4d = t331;
    *(uint8_t*)0x7fff001fee4c = t332;
    *(uint8_t*)0x7fff001fee4b = t333;
    *(uint8_t*)0x7fff001fee4a = t334;
    *(uint8_t*)0x7fff001fee49 = t335;
    *(uint64_t*)0x7fff001fee48 = v6254;

    // 0x14266c08e: mov qword ptr [rcx + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t336;
    *(uint8_t*)0x7fff001fee76 = t337;
    *(uint8_t*)0x7fff001fee75 = t338;
    *(uint8_t*)0x7fff001fee74 = t339;
    *(uint8_t*)0x7fff001fee73 = t340;
    *(uint8_t*)0x7fff001fee72 = t341;
    *(uint8_t*)0x7fff001fee71 = t342;
    *(uint64_t*)0x7fff001fee70 = v6324;

    // 0x14266c0a0: mov qword ptr [rcx + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t343;
    *(uint8_t*)0x7fff001fee96 = t344;
    *(uint8_t*)0x7fff001fee95 = t345;
    *(uint8_t*)0x7fff001fee94 = t346;
    *(uint8_t*)0x7fff001fee93 = t347;
    *(uint8_t*)0x7fff001fee92 = t348;
    *(uint8_t*)0x7fff001fee91 = t349;
    *(uint64_t*)0x7fff001fee90 = v6357;

    // 0x14266c0c3: mov qword ptr [rcx + 0xf0], r15
    *(uint8_t*)0x7fff001fef37 = t350;
    *(uint8_t*)0x7fff001fef36 = t351;
    *(uint8_t*)0x7fff001fef35 = t352;
    *(uint8_t*)0x7fff001fef34 = t353;
    *(uint8_t*)0x7fff001fef33 = t354;
    *(uint8_t*)0x7fff001fef32 = t355;
    *(uint8_t*)0x7fff001fef31 = t356;
    *(uint64_t*)0x7fff001fef30 = v6418;

    // 0x14266c103: mov qword ptr [r8 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t357;
    *(uint8_t*)0x7fff001fefb6 = t358;
    *(uint8_t*)0x7fff001fefb5 = t359;
    *(uint8_t*)0x7fff001fefb4 = t360;
    *(uint8_t*)0x7fff001fefb3 = t361;
    *(uint8_t*)0x7fff001fefb2 = t362;
    *(uint8_t*)0x7fff001fefb1 = t363;
    *(uint64_t*)0x7fff001fefb0 = v6513;

    // 0x14266c167: mov qword ptr [r8 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xbf;
    *(uint8_t*)0x7fff001fefde = 0x89;
    *(uint8_t*)0x7fff001fefdd = 0x26;
    *(uint8_t*)0x7fff001fefdc = 0xad;
    *(uint8_t*)0x7fff001fefdb = 0x75;
    *(uint8_t*)0x7fff001fefda = 0x95;
    *(uint8_t*)0x7fff001fefd9 = 0x93;
    *(uint64_t*)0x7fff001fefd8 = v6628;

    // 0x14266c198: mov qword ptr [r8 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x44;
    *(uint8_t*)0x7fff001fefe1 = 0x92;
    *(uint64_t*)0x7fff001fefe0 = v6681;

    // 0x1403edcba: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xdc;
    *(uint64_t*)0x7fff001fee38 = 0x1403edcbf;

    // 0x1403edcc7: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xdc;
    *(uint64_t*)0x7fff001feff8 = 0x1403edccb;

    // 0x53a6a03001d23bf0: add byte ptr [rax], al
    *(uint8_t*)0x53a6a03001d23bf0 = t364;
    *(uint8_t*)0x53a6a03001d23bf0 = t364;

    // 0x53a6a03001d23bf2: add byte ptr [rax], al
    *(uint8_t*)0x53a6a03001d23bf0 = t365;
    *(uint8_t*)0x53a6a03001d23bf0 = t365;

    // 0x53a6a03001d23bf4: add byte ptr [rax], al
    *(uint8_t*)0x53a6a03001d23bf0 = t366;
    *(uint8_t*)0x53a6a03001d23bf0 = t366;

    // 0x53a6a03001d23bf6: add byte ptr [rax], al
    *(uint8_t*)0x53a6a03001d23bf0 = t367;
    *(uint8_t*)0x53a6a03001d23bf0 = t367;

    // 0x53a6a03001d23bf8: add byte ptr [rax], al
    *(uint8_t*)0x53a6a03001d23bf0 = t368;
    *(uint8_t*)0x53a6a03001d23bf0 = t368;

    // 0x53a6a03001d23bfa: add byte ptr [rax], al
    *(uint8_t*)0x53a6a03001d23bf0 = t369;
    *(uint8_t*)0x53a6a03001d23bf0 = t369;

    // 0x53a6a03001d23bfc: add byte ptr [rax], al
    *(uint8_t*)0x53a6a03001d23bf0 = t370;
    *(uint8_t*)0x53a6a03001d23bf0 = t370;

    // 0x53a6a03001d23bfe: add byte ptr [rax], al
    *(uint8_t*)0x53a6a03001d23bf0 = t371;
    *(uint8_t*)0x53a6a03001d23bf0 = t371;

    // 0x53a6a03001d23c00: add byte ptr [rax], al
    *(uint8_t*)0x53a6a03001d23bf0 = t372;
    *(uint8_t*)0x53a6a03001d23bf0 = t372;

    // 0x53a6a03001d23c02: add byte ptr [rax], al
    *(uint8_t*)0x53a6a03001d23bf0 = t373;
    *(uint8_t*)0x53a6a03001d23bf0 = t373;

    // 0x53a6a03001d23c04: add byte ptr [rax], al
    *(uint8_t*)0x53a6a03001d23bf0 = t374;
    *(uint8_t*)0x53a6a03001d23bf0 = t374;

    // 0x53a6a03001d23c06: add byte ptr [rax], al
    *(uint8_t*)0x53a6a03001d23bf0 = t375;
    *(uint8_t*)0x53a6a03001d23bf0 = t375;

    // 0x53a6a03001d23c08: add byte ptr [rax], al
    *(uint8_t*)0x53a6a03001d23bf0 = t376;
    *(uint8_t*)0x53a6a03001d23bf0 = t376;

    // 0x53a6a03001d23c0a: add byte ptr [rax], al
    *(uint8_t*)0x53a6a03001d23bf0 = t377;
    *(uint8_t*)0x53a6a03001d23bf0 = t377;

    // 0x53a6a03001d23c0c: add byte ptr [rax], al
    *(uint8_t*)0x53a6a03001d23bf0 = t378;
    *(uint8_t*)0x53a6a03001d23bf0 = t378;

    // 0x53a6a03001d23c0e: add byte ptr [rax], al
    *(uint8_t*)0x53a6a03001d23bf0 = t379;
    *(uint8_t*)0x53a6a03001d23bf0 = t379;

    // 0x53a6a03001d23c10: add byte ptr [rax], al
    *(uint8_t*)0x53a6a03001d23bf0 = t380;
    *(uint8_t*)0x53a6a03001d23bf0 = t380;

    // 0x53a6a03001d23c12: add byte ptr [rax], al
    *(uint8_t*)0x53a6a03001d23bf0 = t381;
    *(uint8_t*)0x53a6a03001d23bf0 = t381;

    // 0x53a6a03001d23c14: add byte ptr [rax], al
    *(uint8_t*)0x53a6a03001d23bf0 = t382;
    *(uint8_t*)0x53a6a03001d23bf0 = t382;

    // 0x53a6a03001d23c16: add byte ptr [rax], al
    *(uint8_t*)0x53a6a03001d23bf0 = t383;
    *(uint8_t*)0x53a6a03001d23bf0 = t383;

    // 0x53a6a03001d23c18: add byte ptr [rax], al
    *(uint8_t*)0x53a6a03001d23bf0 = t384;
    *(uint8_t*)0x53a6a03001d23bf0 = t384;

    // 0x53a6a03001d23c1a: add byte ptr [rax], al
    *(uint8_t*)0x53a6a03001d23bf0 = t385;
    *(uint8_t*)0x53a6a03001d23bf0 = t385;

    // 0x53a6a03001d23c1c: add byte ptr [rax], al
    *(uint8_t*)0x53a6a03001d23bf0 = t386;
    *(uint8_t*)0x53a6a03001d23bf0 = t386;

    // 0x53a6a03001d23c1e: add byte ptr [rax], al
    *(uint8_t*)0x53a6a03001d23bf0 = t387;
    *(uint8_t*)0x53a6a03001d23bf0 = t387;

    // 0x53a6a03001d23c20: add byte ptr [rax], al
    *(uint8_t*)0x53a6a03001d23bf0 = t388;
    *(uint8_t*)0x53a6a03001d23bf0 = t388;

    // 0x53a6a03001d23c22: add byte ptr [rax], al
    *(uint8_t*)0x53a6a03001d23bf0 = t389;
    *(uint8_t*)0x53a6a03001d23bf0 = t389;

    // 0x53a6a03001d23c24: add byte ptr [rax], al
    *(uint8_t*)0x53a6a03001d23bf0 = t390;
    *(uint8_t*)0x53a6a03001d23bf0 = t390;

    // 0x53a6a03001d23c26: add byte ptr [rax], al
    *(uint8_t*)0x53a6a03001d23bf0 = t391;
    *(uint8_t*)0x53a6a03001d23bf0 = t391;

    // 0x53a6a03001d23c28: add byte ptr [rax], al
    *(uint8_t*)0x53a6a03001d23bf0 = t392;
    *(uint8_t*)0x53a6a03001d23bf0 = t392;

    // 0x53a6a03001d23c2a: add byte ptr [rax], al
    *(uint8_t*)0x53a6a03001d23bf0 = t393;
    *(uint8_t*)0x53a6a03001d23bf0 = t393;

    // 0x53a6a03001d23c2c: add byte ptr [rax], al
    *(uint8_t*)0x53a6a03001d23bf0 = t394;
    *(uint8_t*)0x53a6a03001d23bf0 = t394;

    // 0x53a6a03001d23c2e: add byte ptr [rax], al
    *(uint8_t*)0x53a6a03001d23bf0 = t395;
    *(uint8_t*)0x53a6a03001d23bf0 = t395;

    // 0x53a6a03001d23c30: add byte ptr [rax], al
    *(uint8_t*)0x53a6a03001d23bf0 = t396;
    *(uint8_t*)0x53a6a03001d23bf0 = t396;

    // 0x53a6a03001d23c32: add byte ptr [rax], al
    *(uint8_t*)0x53a6a03001d23bf0 = t397;
    *(uint8_t*)0x53a6a03001d23bf0 = t397;

    // 0x53a6a03001d23c34: add byte ptr [rax], al
    *(uint8_t*)0x53a6a03001d23bf0 = t398;
    *(uint8_t*)0x53a6a03001d23bf0 = t398;

    // 0x53a6a03001d23c36: add byte ptr [rax], al
    *(uint8_t*)0x53a6a03001d23bf0 = t399;
    *(uint8_t*)0x53a6a03001d23bf0 = t399;

    // 0x53a6a03001d23c38: add byte ptr [rax], al
    *(uint8_t*)0x53a6a03001d23bf0 = t400;
    *(uint8_t*)0x53a6a03001d23bf0 = t400;

    // 0x53a6a03001d23c3a: add byte ptr [rax], al
    *(uint8_t*)0x53a6a03001d23bf0 = t401;
    *(uint8_t*)0x53a6a03001d23bf0 = t401;

    // 0x53a6a03001d23c3c: add byte ptr [rax], al
    *(uint8_t*)0x53a6a03001d23bf0 = t402;
    *(uint8_t*)0x53a6a03001d23bf0 = t402;

    // 0x53a6a03001d23c3e: add byte ptr [rax], al
    *(uint8_t*)0x53a6a03001d23bf0 = t403;
    *(uint8_t*)0x53a6a03001d23bf0 = t403;

    // 0x53a6a03001d23c40: add byte ptr [rax], al
    *(uint8_t*)0x53a6a03001d23bf0 = t404;
    *(uint8_t*)0x53a6a03001d23bf0 = t404;

    // 0x53a6a03001d23c42: add byte ptr [rax], al
    *(uint8_t*)0x53a6a03001d23bf0 = t405;
    *(uint8_t*)0x53a6a03001d23bf0 = t405;

    // 0x53a6a03001d23c44: add byte ptr [rax], al
    *(uint8_t*)0x53a6a03001d23bf0 = t406;
    *(uint8_t*)0x53a6a03001d23bf0 = t406;
```
