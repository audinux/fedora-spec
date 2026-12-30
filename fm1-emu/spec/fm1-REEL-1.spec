# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-REEL-1.webp

Name: fm1-REEL-1
Version: 5.0
Release: 1%{?dist}
Summary: A tape-reel sampler: record from a phone or computer over USB, cut the reel into splices and play them as overlapping genes on four drifting tracks, with sequencer, note loop, ARP, chords, delay, reverb freeze, EQ, LFOs and macros. New in 5.0: a MIDI page (clock in and out, tracks that follow it…
License: MPL-2.0
URL: https://github.com/rubenbass/fm1-reel1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/reel1-5.0.fwsc

%description
A tape-reel sampler: record from a phone or computer over USB, cut the reel into splices and play them as overlapping genes on four drifting tracks, with sequencer, note loop, ARP, chords, delay, reverb freeze, EQ, LFOs and macros. New in 5.0: a MIDI page (clock in and out, tracks that follow it…

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 5.0-1
- update to Wed Dec 30 2026-1