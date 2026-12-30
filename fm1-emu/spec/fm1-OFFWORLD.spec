# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-OFFWORLD.webp

Name: fm1-OFFWORLD
Version: 0.7.0
Release: 1%{?dist}
Summary: A drone synth in the spirit of 80s sci-fi film scores: colossal brass, endless reverb, rain on neon. Macro knobs on sweetspots, DRONE, EPIC, a low split the melody follows, GLIDE, key pressure, CUES, MEMORY, and eight night-city scenes on the screen that light up with your notes.
License: MPL-2.0
URL: https://github.com/swtdr34mz-afk/OFFWORLD
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/offworld-0.7.0.fwsc

%description
A drone synth in the spirit of 80s sci-fi film scores: colossal brass, endless reverb, rain on neon. Macro knobs on sweetspots, DRONE, EPIC, a low split the melody follows, GLIDE, key pressure, CUES, MEMORY, and eight night-city scenes on the screen that light up with your notes.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.7.0-1
- update to Wed Dec 30 2026-1