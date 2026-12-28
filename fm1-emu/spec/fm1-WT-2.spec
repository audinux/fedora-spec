# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# fm1-WT-2.webp

Name: fm1-WT-2
Version: 41
Release: 1%{?dist}
Summary: Open-source, Elektron-style wavetable and Reese-bass synth for the FM-1, with its own workflow: Vowel filter, MORPH TO, LFOs drawn on the keyboard, 64-step sequencer. The Chrome web editor now mirrors the FM-1 screen. An iOS and iPad companion app, also standalone, is in review with Apple.
License: GPL-3.0
URL: https://github.com/DedrichVonDorn/WT-2
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/wt2-41.fwsc

%description
Open-source, Elektron-style wavetable and Reese-bass synth for the FM-1, with its own workflow: Vowel filter, MORPH TO, LFOs drawn on the keyboard, 64-step sequencer. The Chrome web editor now mirrors the FM-1 screen. An iOS and iPad companion app, also standalone, is in review with Apple.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Mon Dec 28 2026 Yann Collette <ycollette.nospam@free.fr> - 41-1
- update to Mon Dec 28 2026-1