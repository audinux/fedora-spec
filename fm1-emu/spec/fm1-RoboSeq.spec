# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-RoboSeq.webp

Name: fm1-RoboSeq
Version: 0.1.2
Release: 1%{?dist}
Summary: Two robots walk a board of belts, rotators and zaps, and their moves are the music: a band with a lead, an answer, bass, drums and chords. Program them live, build their board, nudge them off their program, play a solo over them, or steer them yourselves in a two-player battle on the beat.
License: GPL-3.0
URL: https://github.com/joakimskurk/fm1roboseq
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/roboseq-0.1.2.fwsc

%description
Two robots walk a board of belts, rotators and zaps, and their moves are the music: a band with a lead, an answer, bass, drums and chords. Program them live, build their board, nudge them off their program, play a solo over them, or steer them yourselves in a two-player battle on the beat.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.2-1
- update to Wed Dec 30 2026-1